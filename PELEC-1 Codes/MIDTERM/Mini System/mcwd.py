import os
import sys
from datetime import datetime, timedelta

DATE_FMT = "%m/%d/%Y"
DUE_DAYS = 15
ERR_ROW = 20

CONSUMER_TYPE = "Regular"
METER_BRAND = "ARAD"
METER_SERIAL = "2021-04911"
METER_SIZE = "1/2''"

TARIFFS = [
    (datetime(2025, 10, 1), 235.60,
     [(20, 26.04), (30, 30.64), (float("inf"), 75.02)]),

    (datetime(2026, 4, 1), 259.16,
     [(20, 28.64), (30, 33.71), (float("inf"), 82.52)]),
]

FRANCHISE_TAX_RATE = 0.02
PCA_PER_CUM = 0.00
PWA_PER_CUM = 0.00

LABELS = [
    (1, 38, "MCWD Billing Calculator"),
    (3, 12, "CONSUMER INFORMATION"),
    (4, 1, "Name          : "),
    (5, 1, "Address       : "),
    (6, 1, "Consumer Type : "),
    (7, 1, "Account Code  : "),
    (9, 25, "METER INFORMATION"),
    (10, 1, "Brand         : "),
    (11, 1, "Serial Number : "),
    (12, 1, "Size          : "),
    (13, 1, "Period From   : "),
    (14, 1, "Period To     : "),
    (15, 1, "Due Date      : "),
    (3, 76, "Billing Details"),
    (4, 52, "Charges"),
    (4, 80, "Period"),
    (4, 92, "Amount"),
    (5, 52, "WATER FEE"),
    (6, 52, "FRANCHISE TAX"),
    (7, 52, "PCA"),
    (8, 52, "PWA"),
    (11, 30, "Date"),
    (11, 43, "Reading"),
    (11, 53, "Consumption"),
    (11, 80, "Total Sales".ljust(16) + ": "),
    (12, 80, "Previous Balance".ljust(16) + ": "),
    (13, 80, "Advance Payment".ljust(16) + ": "),
    (15, 80, "Total Amount Due".ljust(16) + ": "),
]

CONFIRM_LABEL = (16, 30, "Are All Entries Correct? (Y/N): ")
AGAIN_LABEL = (18, 1, "Do you want to compute another bill? (Y/N): ")

F = {
    "name": (4, 17, 30), "address": (5, 17, 30),
    "type": (6, 17, 12), "account": (7, 17, 12),
    "brand": (10, 17, 12), "serial": (11, 17, 12), "size": (12, 17, 12),
    "period_from": (13, 17, 12), "period_to": (14, 17, 12), "due": (15, 17, 12),
    "cur_date": (12, 30, 12), "prev_date": (13, 30, 12),
    "cur_read": (12, 45, 8), "prev_read": (13, 45, 8), "consumption": (12, 55, 8),
    "period_1": (5, 80, 8), "period_2": (6, 80, 8),
    "period_3": (7, 80, 8), "period_4": (8, 80, 8),
    "amount_1": (5, 92, 10), "amount_2": (6, 92, 10),
    "amount_3": (7, 92, 10), "amount_4": (8, 92, 10),
    "total_sales": (11, 98, 12), "prev_balance": (12, 98, 12),
    "advance": (13, 98, 12), "total_due": (15, 98, 12),
    "confirm": (16, 62, 3),
    "again": (18, 45, 3),
}


def put(row, col, text=""):
    """Move the cursor to (row, col) and write text there."""
    sys.stdout.write(f"\033[{row};{col}H{text}")
    sys.stdout.flush()


def show(field, text, right=False):
    """Write a value into its field on the screen."""
    row, col, width = F[field]
    put(row, col, str(text).rjust(width) if right else str(text).ljust(width))


def error(message=""):
    """Show an error on the error row (or just clear the row if no message)."""
    put(ERR_ROW, 1, " " * 100)
    if message:
        put(ERR_ROW, 1, "! " + message)


def ask(field, kind, check=None):
    """Let the user type into a field until the value is valid.
    kind: text / date / int / money / yn.  check: optional (test, error message)."""
    row, col, width = F[field]
    while True:
        put(row, col, " " * width)
        put(row, col)
        raw = input().strip()
        try:
            if kind == "text":
                if not raw:
                    raise ValueError("This field cannot be empty.")
                if len(raw) > width:
                    raise ValueError(f"Maximum of {width} characters.")
                value = raw
            elif kind == "date":
                try:
                    value = datetime.strptime(raw, DATE_FMT)
                except ValueError:
                    raise ValueError("Use the format MM/DD/YYYY (e.g., 10/11/2025).")
            elif kind == "yn":
                if raw.upper() not in ("Y", "N"):
                    raise ValueError("Please type Y or N.")
                value = raw.upper()
            else:  # int or money
                try:
                    value = int(raw) if kind == "int" else (float(raw.replace(",", "")) if raw else 0.0)
                except ValueError:
                    raise ValueError("Please enter a whole number." if kind == "int"
                                     else "Please enter an amount (or press Enter for 0).")
                if value < 0:
                    raise ValueError("Must not be negative.")
            if check and not check[0](value):
                raise ValueError(check[1])
        except ValueError as problem:
            error(str(problem))
            continue
        error()
        return value


def compute_charges(period_to, consumption):
    """Return the four charges using the latest tariff in effect on Period To."""
    _, fee, brackets = ([t for t in TARIFFS if period_to >= t[0]] or [TARIFFS[0]])[-1]
    lower = 10
    for upper, rate in brackets:
        fee += max(min(consumption, upper) - lower, 0) * rate
        lower = upper
    water = round(fee, 2)
    pca = round(consumption * PCA_PER_CUM, 2)
    return [water, round((water + pca) * FRANCHISE_TAX_RATE, 2), pca,
            round(consumption * PWA_PER_CUM, 2)]


def collect_entries():
    """Ask for every entry; return (period_to, consumption)."""
    ask("name", "text")
    ask("address", "text")
    show("type", CONSUMER_TYPE)
    ask("account", "text")
    show("brand", METER_BRAND)
    show("serial", METER_SERIAL)
    show("size", METER_SIZE)

    period_from = ask("period_from", "date")
    show("period_from", period_from.strftime(DATE_FMT))
    period_to = ask("period_to", "date",
                    (lambda v: v >= period_from, "Period To cannot be earlier than Period From."))
    show("period_to", period_to.strftime(DATE_FMT))

    show("due", (period_to + timedelta(days=DUE_DAYS)).strftime(DATE_FMT))
    show("cur_date", period_to.strftime(DATE_FMT))
    show("prev_date", period_from.strftime(DATE_FMT))
    for i in range(4):  # month of Period To plus the 3 months before it
        n = period_to.year * 12 + period_to.month - 1 - i
        show(f"period_{i + 1}", f"{n % 12 + 1:02d}/{n // 12}")

    prev_read = ask("prev_read", "int")
    show("prev_read", prev_read)
    cur_read = ask("cur_read", "int",
                   (lambda v: v >= prev_read, "Current reading cannot be lower than the previous reading."))
    show("cur_read", cur_read)
    show("consumption", cur_read - prev_read)
    return period_to, cur_read - prev_read


if __name__ == "__main__":
    if os.name == "nt":
        os.system("mode con: cols=115 lines=30")
        os.system("")

    while True:
        while True:
            sys.stdout.write("\033[2J\033[H")
            for label in LABELS:
                put(*label)
            period_to, consumption = collect_entries()
            put(*CONFIRM_LABEL)
            if ask("confirm", "yn") == "Y":
                break

        charges = compute_charges(period_to, consumption)
        for i, amount in enumerate(charges, start=1):
            show(f"amount_{i}", f"{amount:,.2f}", right=True)

        total_sales = round(sum(charges), 2)
        show("total_sales", f"{total_sales:,.2f}", right=True)

        previous_balance = ask("prev_balance", "money")
        show("prev_balance", f"{previous_balance:,.2f}", right=True)

        advance = ask("advance", "money")
        show("advance", f"-{advance:,.2f}" if advance > 0 else f"{advance:,.2f}", right=True)

        show("total_due", f"{round(total_sales + previous_balance - advance, 2):,.2f}", right=True)

        put(*AGAIN_LABEL)
        if ask("again", "yn") == "N":
            break

    put(ERR_ROW + 1, 1)
    print()
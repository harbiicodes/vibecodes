"""
Program File Name: mtp_mlas.py
Description: A Python program that will generate a Loan
             Amortization Payment Schedule
Author: Harvey S. Arguelles
Date Started: October 04, 2025
Date Finished: October 25, 2025
Submitted to: Rey Cal
"""

import calendar
import os
import sys
from datetime import date, timedelta

WIDTH = 100
ERR_ROW = 9

# Fixed screen layout: (row, column, text)
LABELS = [
    (1, 1, "MTP-MLAS (Modified Loan Amortization Schedule)".center(WIDTH)),
    (3, 1, f"{'Borrower' + chr(39) + 's Name':<16}: "),
    (4, 1, f"{'Business Name':<16}: "),
    (5, 1, f"{'Mode of Payment':<16}: D - Daily"),
    (6, 19, "W - Weekly"),
    (7, 19, "M - Monthly"),
    (8, 1, ">> "),
    (3, 50, f"{'Address':<17}: "),
    (4, 50, f"{'Monthly Income':<17}: "),
    (5, 50, f"{'Loan Amount':<17}: "),
    (6, 50, f"{'Interest Rate %':<17}: "),
    (7, 50, f"{'Terms of Payment':<17}: "),
]

# Where each answer is typed or shown: (row, column, width)
F = {
    "name": (3, 19, 30), "company": (4, 19, 30), "mode": (8, 4, 1),
    "address": (3, 69, 30), "salary": (4, 69, 14), "loan": (5, 69, 14),
    "rate": (6, 69, 14), "terms": (7, 69, 14), "again": (0, 26, 1),
}

# Mode -> (interest rate %, number of payments, terms label)
MODES = {"D": (20, 30, "30 days"), "W": (15, 5, "5 weeks"), "M": (10, 1, "1 month")}


def add_months(d, months):
    """Return date d moved forward by a number of months."""
    year, month = divmod(d.month - 1 + months, 12)
    year, month = d.year + year, month + 1
    return date(year, month, min(d.day, calendar.monthrange(year, month)[1]))


def get_interest_divisor(mode, payment_no):
    """Divisor applied to (Interest Rate) depending on mode and payment no."""
    if mode == "D":
        return 16 if payment_no <= 10 else 15 if payment_no <= 25 else 14
    return 3 if mode == "W" else 1


def next_date(start, mode, n):
    """Payment date for the nth payment (n starts at 0)."""
    if mode == "D":
        return start + timedelta(days=n)
    return start + timedelta(weeks=n) if mode == "W" else add_months(start, n)


def put(row, col, text=""):
    """Move the cursor to (row, col) and write text there."""
    sys.stdout.write(f"\033[{row};{col}H{text}")
    sys.stdout.flush()


def show(field, text):
    """Write a value into its field on the screen."""
    row, col, width = F[field]
    put(row, col, str(text).ljust(width))


def error(message=""):
    """Show an error on the error row (or just clear the row if no message)."""
    put(ERR_ROW, 1, " " * WIDTH)
    if message:
        put(ERR_ROW, 1, "! " + message)


def ask(field, kind):
    """Let the user type into a field until the value is valid.
    kind: text / money / loan / mode / yn."""
    row, col, width = F[field]
    while True:
        put(row, col, " " * width)
        put(row, col)
        raw = value = input().strip()
        problem = None
        if kind == "text":
            problem = ("This field cannot be empty." if not raw else
                       f"Maximum of {width} characters." if len(raw) > width else None)
        elif kind in ("mode", "yn"):
            value = raw.upper()
            if value not in ("D", "W", "M") if kind == "mode" else value not in ("Y", "N"):
                problem = "Please type D, W, or M." if kind == "mode" else "Please type Y or N."
        else:  # money or loan
            try:
                value = float(raw.replace(",", ""))
                if value < 0 or (kind == "loan" and value == 0):
                    problem = "Must be more than 0." if kind == "loan" else "Must not be negative."
            except ValueError:
                problem = "Please enter an amount."
        error(problem or "")
        if not problem:
            return value


if __name__ == "__main__":
    if os.name == "nt":
        os.system("mode con: cols=100 lines=54")
        os.system("")

    while True:
        sys.stdout.write("\033[2J\033[H")
        for row, col, text in LABELS:
            put(row, col, text)

        name, address, company = ask("name", "text"), ask("address", "text"), ask("company", "text")
        salary = ask("salary", "money")
        show("salary", f"{salary:,.2f}")
        loan = ask("loan", "loan")
        show("loan", f"{loan:,.2f}")
        mode = ask("mode", "mode")

        rate, terms, terms_label = MODES[mode]
        show("rate", rate)
        show("terms", terms_label)

        header = (f"{'No. of':<9}{'Payment':<12}{'Beginning':>12}"
                  f"{'Principal':>12}{'Interest':>10}{'D/W/M':>12}{'Ending':>12}")
        header2 = (f"{'Payments':<9}{'Date':<12}{'Balance':>12}"
                   f"{'Payment':>12}{'Amount':>10}{'Payment':>12}{'Balance':>12}")
        put(10, 1, "Schedule of Payments".center(WIDTH))
        put(12, 1, header)
        put(13, 1, header2)
        put(14, 1, "-" * len(header))

        start_date, beginning, total_interest, total_payment = date.today(), loan, 0.0, 0.0
        for n in range(1, terms + 1):
            principal = loan / terms
            interest = beginning * (rate / 100) / get_interest_divisor(mode, n)
            payment = principal + interest
            ending = beginning - principal
            if abs(ending) < 0.005:
                ending = 0.0

            pay_date = next_date(start_date, mode, n - 1)
            put(14 + n, 1, f"{n:<9}{pay_date.strftime('%m/%d/%Y'):<12}"
                           f"{beginning:>12,.2f}{principal:>12,.2f}"
                           f"{interest:>10,.2f}{payment:>12,.2f}{ending:>12,.2f}")

            total_interest += interest
            total_payment += payment
            beginning = ending

        row = 15 + terms
        put(row, 1, "-" * len(header))
        put(row + 1, 1, f"{'TOTAL':<9}{'':<12}{'':>12}{loan:>12,.2f}"
                        f"{total_interest:>10,.2f}{total_payment:>12,.2f}")
        put(row + 3, 1, f"Borrower: {name} | Address: {address} | "
                        f"Company: {company} | Monthly Salary: {salary:,.2f}")

        row += 5
        F["again"] = (row, 26, 1)
        ERR_ROW = row + 1
        put(row, 1, "Another borrower? (Y/N): ")
        if ask("again", "yn") == "N":
            break

    put(ERR_ROW + 1, 1)
    print()
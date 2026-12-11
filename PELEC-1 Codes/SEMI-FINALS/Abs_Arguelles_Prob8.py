from abc import ABC, abstractmethod

class Payment(ABC):
    def __init__(self, amount):
        self.amount = amount

    @abstractmethod
    def pay(self): pass


class CashPayment(Payment):
    def __init__(self, amount, cash_given):
        super().__init__(amount)
        self.cash_given = cash_given

    def pay(self):
        if self.cash_given < self.amount:
            print(f"\n\tInsufficient cash. Short by {self.amount - self.cash_given:,.2f}.")
            return False

        print(f"\n\tCash payment of {self.amount:,.2f} accepted.")
        print(f"\tChange: {self.cash_given - self.amount:,.2f}")
        return True


class CardPayment(Payment):
    def __init__(self, amount, card_number):
        super().__init__(amount)
        self.card_number = card_number

    def pay(self):
        masked = "*" * (len(self.card_number) - 4) + self.card_number[-4:]
        print(f"\n\tCard payment of {self.amount:,.2f} approved.")
        print(f"\tCard Number: {masked}")
        return True


def get_amount(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("\tAmount must be positive. Try again.")
                continue
            return value
        except ValueError:
            print("\tPlease enter valid amount.")


if __name__ == "__main__":

    while True:
        print("\n\tOOP Pillar #2 ABSTRACTION")
        print("\n\tPAYMENT PROCESSING MENU")
        print("\n\t1. Cash Payment")
        print("\n\t2. Card Payment")
        print("\n\t0. Exit")
        choice = input("\tSelect Payment Method: ").strip()

        if choice == "0":
            print("\n\tGoodbye!")
            break

        elif choice == "1":
            amount = get_amount("\n\tEnter Amount to Pay: ")
            cash = get_amount("\tEnter Cash Given: ")
            payment = CashPayment(amount, cash)
            payment.pay()

        elif choice == "2":
            amount = get_amount("\n\tEnter Amount to Pay: ")
            card_no = input("\tEnter Card Number: ").strip()
            if not card_no.isdigit() or len(card_no) < 8:
                print("\n\tInvalid card number. Please try again.")
                continue
            payment = CardPayment(amount, card_no)
            payment.pay()

        else:
            print("\n\tInvalid choice. Please try again.")

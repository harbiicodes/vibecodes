class BankAcct:
    def __init__(self, account_name, account_number, initial_balance=0.0):
        self.account_name = account_name
        self.account_number = account_number
        self._balance = 0.0
        if initial_balance > 0:
            self._balance = initial_balance

    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            print(f"\t Deposit Amount must be positive. You entered: {amount}")
            return False

        self._balance += amount
        print(f"\n\t\t Deposited {amount:,.2f}")
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print(f"\t Withdrawal Amount must be positive. You entered: {amount}")
            return False

        if amount > self._balance:
            print(f"\t Overdraft! You tried to withdraw {amount:,.2f} "
                  f"but only {self._balance:,.2f} available.")
            return False

        self._balance -= amount
        print(f"\t Withdrawn {amount:,.2f}")
        print(f"\t New balance: {self._balance:,.2f}")
        return True

    def check_balance(self):
        print(f"\t\tAccount Name: {self.account_name}")
        print(f"\t\tAccount Number: {self.account_number}")
        print(f"\t\tCurrent Balance: {self._balance:,.2f}")
        return self._balance


if __name__ == "__main__":

    print("\n\n\t OOP Pillar #1 ENCAPSULATION")
    print("\n\t BANK OF PELEC-1")
    print("\t*** Opening a New Bank Account *")
    name = input("\tAccount name: ")
    acct_no = input("\tAccount number: ")

    while True:
        try:
            initial = float(input("\tInitial Deposit: "))
            if initial <= 0:
                print("\tInitial balance must be positive. Try again.")  # FIX: message
                continue
            break
        except ValueError:
            print("\tPlease enter valid amount.")

    acct = BankAcct(name, acct_no, initial)

    while True:

        print("\n\t\t MENU")
        print("\t 1. Deposit")
        print("\t 2. Withdraw")
        print("\t 3. Check Balance")
        print("\t 4. Exit")

        choice = int(input("\tChoose option 1-4: "))

        if choice == 1:
            try:
                amt = float(input("\n\tEnter Amount to Deposit: "))
                acct.deposit(amt)
            except ValueError:
                print("\tPlease enter valid amount.")

        elif choice == 2:
            try:
                amt = float(input("\n\tEnter Amount to Withdraw: "))
                acct.withdraw(amt)
            except ValueError:
                print("\tPlease enter valid amount.")

        elif choice == 3:
            print("\n\t*** Account Information *")
            print("\t=============================")
            acct.check_balance()

        elif choice == 4:
            print("\n\t*** Exiting *")
            break

        else:
            print("\n\tInvalid Option. Please Choose 1, 2, 3, or 4 only.")

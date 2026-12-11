class Account:
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0.0

    def deposit(self, amount):
        if amount <= 0:
            print(f"\n\tDeposit Amount must be positive. You entered: {amount}")
            return False

        self.balance += amount
        print(f"\n\tDeposited {amount:,.2f}")
        return True

    def info(self):
        print(f"\tOwner: {self.owner}")
        print(f"\tBalance: {self.balance:,.2f}")


class SavingsAccount(Account):
    def __init__(self, owner, interest_rate):
        super().__init__(owner)
        self.interest_rate = interest_rate

    def add_interest(self):
        interest = self.balance * (self.interest_rate / 100)
        self.balance += interest
        print(f"\n\tInterest of {interest:,.2f} added at {self.interest_rate}%.")


class CheckingAccount(Account):
    def __init__(self, owner, overdraft_limit):
        super().__init__(owner)
        self.overdraft_limit = overdraft_limit

    def info(self):
        super().info()
        print(f"\tOverdraft Limit: {self.overdraft_limit:,.2f}")


def get_amount(prompt, allow_zero=False):
    while True:
        try:
            value = float(input(prompt))
            if value < 0 or (value == 0 and not allow_zero):
                print("\tAmount must be positive. Try again.")
                continue
            return value
        except ValueError:
            print("\tPlease enter valid amount.")


if __name__ == "__main__":

    print("\n\t OOP Pillar #3 INHERITANCE")

    print("\n\t** Enter Savings Account Data **")
    s_owner = input("\n\tEnter Owner's Name: ").strip()
    savings = SavingsAccount(s_owner, get_amount("\tEnter Interest Rate (%): ", allow_zero=True))
    savings.deposit(get_amount("\tEnter Amount to Deposit: "))
    savings.add_interest()
    print("\n\t*** Savings Account Information *")
    savings.info()

    print("\n\t** Enter Checking Account Data **")
    c_owner = input("\n\tEnter Owner's Name: ").strip()
    checking = CheckingAccount(c_owner, get_amount("\tEnter Overdraft Limit: ", allow_zero=True))
    checking.deposit(get_amount("\tEnter Amount to Deposit: "))
    print("\n\t*** Checking Account Information *")
    checking.info()
    print("\n\n")

class Person:

    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname


class Customer(Person):

    def __init__(self, firstname, lastname, account_number, balance):
        super().__init__(firstname, lastname)
        self.account_number = account_number
        self.balance = balance

    def __str__(self):
        return f"Name: {self.firstname} {self.lastname}, Account Number: {self.account_number}, Balance: {self.balance}"

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            return False
        else:
            self.balance -= amount
            return True


def create_client():
    firstname = input("Enter first name: ")
    lastname = input("Enter last name: ")
    account_number = input("Enter account number: ")
    balance = float(input("Enter balance: "))

    return Customer(firstname, lastname, account_number, balance)


def run_bank():
    client = create_client()

    print("\nClient created:")
    print(client)

    while True:
        print("\nWhat would you like to do? (deposit / withdraw / exit)")
        action = input("> ")

        if action == "deposit":
            amount = float(input("Deposit amount: "))
            client.deposit(amount)
            print("Deposit successful.")
            print("Updated balance:", client.balance)

        elif action == "withdraw":
            amount = float(input("Withdraw amount: "))
            success = client.withdraw(amount)

            if success:
                print("Withdrawal successful.")
            else:
                print("Insufficient funds — transaction canceled.")

            print("Updated balance:", client.balance)

        elif action == "exit":
            print("\nFinal account summary:")
            print(client)
            print("Goodbye!")
            break



run_bank()

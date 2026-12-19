# Yash Kumar Singh | RU-25-11630 | Unit 3 | Question 3.1
"""Multi-account banking CLI with integer-rupee balances."""

class BankAccount:
    total_accounts = 0
    interest_rate = 3.5

    def __init__(self, number):
        if not self.valid_number(number):
            raise ValueError("Enter a six-digit account number.")
        self._account_number = number
        self.__balance = 0
        self.history = []
        BankAccount.total_accounts += 1

    @property
    def balance(self):
        return self.__balance

    @staticmethod
    def valid_number(number):
        return len(number) == 6 and number.isascii() and number.isdigit()

    @classmethod
    def update_interest_rate(cls, rate):
        if not 0 <= rate <= 100:
            raise ValueError("Rate must be between 0 and 100.")
        cls.interest_rate = rate

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive.")
        self.__balance += amount
        self.history.append(f"Deposited Rs {amount}")

    def withdraw(self, amount):
        if not 0 < amount <= self.__balance:
            raise ValueError("Invalid amount or insufficient funds.")
        self.__balance -= amount
        self.history.append(f"Withdrew Rs {amount}")

    def transfer(self, other, amount):
        if self is other:
            raise ValueError("Choose a different destination account.")
        if not 0 < amount <= self.__balance:
            raise ValueError("Invalid amount or insufficient funds.")
        self.__balance -= amount
        other.__balance += amount
        self.history.append(f"Sent Rs {amount} to {other._account_number}")
        other.history.append(f"Received Rs {amount} from {self._account_number}")


def main():
    accounts = {}
    while True:
        print("\n1 Create | 2 Deposit | 3 Withdraw | 4 Transfer")
        print("5 View account | 6 Set interest rate | 7 Bank summary | 0 Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "0":
                break
            if choice == "1":
                number = input("New account number: ").strip()
                if number in accounts:
                    raise ValueError("Account already exists.")
                accounts[number] = BankAccount(number)
                print("Account created.")
            elif choice in {"2", "3", "4", "5"}:
                account = accounts[input("Account number: ").strip()]
                if choice == "5":
                    print(f"Balance: Rs {account.balance}")
                    print(*account.history, sep="\n")
                else:
                    amount = int(input("Amount in rupees: "))
                    if choice == "2":
                        account.deposit(amount)
                    elif choice == "3":
                        account.withdraw(amount)
                    else:
                        other = accounts[input("Destination: ").strip()]
                        account.transfer(other, amount)
                    print(f"Balance: Rs {account.balance}")
            elif choice == "6":
                BankAccount.update_interest_rate(float(input("Rate (%): ")))
                print("Interest rate updated.")
            elif choice == "7":
                print(f"Accounts: {BankAccount.total_accounts}")
                print(f"Interest rate: {BankAccount.interest_rate}%")
            else:
                print("Invalid option.")
        except KeyError:
            print("Account not found.")
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()


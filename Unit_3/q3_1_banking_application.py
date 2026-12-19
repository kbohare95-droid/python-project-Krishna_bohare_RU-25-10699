"""
Name: Krishna Bohare
Roll Number: RU-25-10699
Unit: Unit 3 - Object-Oriented Programming in Python
Question Number: 3.1 - Multi-Account Banking Application
"""

from datetime import datetime


class BankAccount:
    """Encapsulated bank account supporting deposits, withdrawals, and transfers."""

    total_accounts = 0
    interest_rate = 4.5  # Annual percentage rate

    def __init__(self, account_number: str, holder_name: str, initial_balance: float = 0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must follow format ACC followed by 4 digits (e.g., ACC1001).")
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self._account_number = account_number
        self.holder_name = holder_name
        self.__balance = float(initial_balance)
        self.transaction_history = []
        BankAccount.total_accounts += 1
        self._log_transaction("OPEN", initial_balance, "Account created")

    @property
    def account_number(self) -> str:
        return self._account_number

    @property
    def balance(self) -> float:
        return self.__balance

    def _log_transaction(self, tx_type: str, amount: float, note: str) -> None:
        self.transaction_history.append({
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type": tx_type,
            "amount": amount,
            "balance_after": self.__balance,
            "note": note,
        })

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        self._log_transaction("DEPOSIT", amount, "Cash/Online deposit")

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise ValueError(f"Overdraft blocked: Available balance is INR {self.__balance:.2f}.")
        self.__balance -= amount
        self._log_transaction("WITHDRAW", amount, "Cash/Online withdrawal")

    def transfer(self, target_account: "BankAccount", amount: float) -> None:
        if target_account is self:
            raise ValueError("Cannot transfer to the same account.")
        if amount <= 0:
            raise ValueError("Transfer amount must be positive.")
        if amount > self.__balance:
            raise ValueError(f"Overdraft blocked: Available balance is INR {self.__balance:.2f}.")

        self.__balance -= amount
        target_account.__balance += amount
        self._log_transaction("TRANSFER_OUT", amount, f"To {target_account.account_number}")
        target_account._log_transaction("TRANSFER_IN", amount, f"From {self._account_number}")

    @classmethod
    def update_interest_rate(cls, new_rate: float) -> None:
        if new_rate <= 0 or new_rate > 20:
            raise ValueError("Interest rate must be between 0% and 20%.")
        cls.interest_rate = new_rate

    @staticmethod
    def validate_account_number(acc_no: str) -> bool:
        return len(acc_no) == 7 and acc_no.startswith("ACC") and acc_no[3:].isdigit()

    def display_summary(self) -> None:
        print(
            f"  {self._account_number} | Holder: {self.holder_name:<18} | "
            f"Balance: INR {self.__balance:>10.2f} | Rate: {self.interest_rate}%"
        )


def main() -> None:
    accounts = {
        "ACC1001": BankAccount("ACC1001", "Krishna Bohare", 15000.0),
        "ACC1002": BankAccount("ACC1002", "Aarav Sharma", 8500.0),
    }

    print("=" * 68)
    print("         UNIT 3.1: MULTI-ACCOUNT BANKING APPLICATION")
    print("=" * 68)

    while True:
        print(f"\n[Active Accounts: {BankAccount.total_accounts} | Bank Interest Rate: {BankAccount.interest_rate}%]")
        print("  1. Create Account")
        print("  2. Deposit Funds")
        print("  3. Withdraw Funds")
        print("  4. Transfer Between Accounts")
        print("  5. Update Bank Interest Rate (@classmethod)")
        print("  6. View All Accounts & Transaction History")
        print("  7. Exit")

        choice = input("\nChoose an option (1-7): ").strip()
        try:
            if choice == "1":
                acc_no = input("  Account Number (e.g., ACC1003): ").strip().upper()
                if acc_no in accounts:
                    print("  [!] Account number already exists.")
                    continue
                name = input("  Account Holder Name: ").strip()
                bal = float(input("  Initial Deposit (INR): ").strip())
                accounts[acc_no] = BankAccount(acc_no, name, bal)
                print(f"  [+] Account {acc_no} created successfully.")
            elif choice == "2":
                acc_no = input("  Account Number: ").strip().upper()
                amt = float(input("  Deposit Amount: ").strip())
                accounts[acc_no].deposit(amt)
                print(f"  [+] Deposited INR {amt:.2f}. New Balance: INR {accounts[acc_no].balance:.2f}")
            elif choice == "3":
                acc_no = input("  Account Number: ").strip().upper()
                amt = float(input("  Withdrawal Amount: ").strip())
                accounts[acc_no].withdraw(amt)
                print(f"  [+] Withdrawn INR {amt:.2f}. New Balance: INR {accounts[acc_no].balance:.2f}")
            elif choice == "4":
                src = input("  From Account: ").strip().upper()
                dst = input("  To Account  : ").strip().upper()
                amt = float(input("  Amount      : ").strip())
                accounts[src].transfer(accounts[dst], amt)
                print(f"  [+] Transferred INR {amt:.2f} from {src} to {dst}.")
            elif choice == "5":
                rate = float(input("  New Annual Interest Rate (%): ").strip())
                BankAccount.update_interest_rate(rate)
                print(f"  [+] Updated bank interest rate to {BankAccount.interest_rate}%.")
            elif choice == "6":
                print("\n--- Account Summaries ---")
                for acc in accounts.values():
                    acc.display_summary()
                    for tx in acc.transaction_history:
                        print(
                            f"      [{tx['time']}] {tx['type']:<12} INR {tx['amount']:>9.2f} "
                            f"| Bal: {tx['balance_after']:>9.2f} ({tx['note']})"
                        )
            elif choice == "7":
                print("Thank you for using the Multi-Account Banking App.")
                break
            else:
                print("  [!] Invalid choice. Enter 1-7.")
        except KeyError:
            print("  [!] Account not found.")
        except ValueError as err:
            print(f"  [!] Error: {err}")


if __name__ == "__main__":
    main()

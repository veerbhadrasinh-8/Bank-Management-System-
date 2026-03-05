from bank import Bank


def main():
    bank = Bank()

    while True:
        try:
            print("\n1.Open Account")
            print("2.Login")
            print("3.Deposit")
            print("4.Withdraw")
            print("5.Transfer")
            print("6.Show Transactions")
            print("7.Take Loan")
            print("8.Pay EMI")
            print("9.Close Account")
            print("10.Show Bank Total")
            print("11.Logout")
            print("12.Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                bank.open_account(
                    input("Name: "),
                    input("Password: ")
                )

            elif choice == "2":
                bank.login(
                    input("Account Number: "),
                    input("Password: ")
                )

            elif choice == "3":
                bank.deposit(float(input("Amount: ")))

            elif choice == "4":
                bank.withdraw(float(input("Amount: ")))

            elif choice == "5":
                bank.transfer(
                    input("Recipient Account: "),
                    float(input("Amount: "))
                )

            elif choice == "6":
                bank.show_transactions()

            elif choice == "7":
                bank.take_loan(
                    float(input("Loan Amount: ")),
                    int(input("Years: "))
                )

            elif choice == "8":
                bank.pay_emi()

            elif choice == "9":
                bank.close_account()

            elif choice == "10":
                bank.show_bank_total()

            elif choice == "11":
                bank.logout()

            elif choice == "12":
                print("Exiting !")
                break

            else:
                print("Invalid choice!")

        except ValueError:
            print("Invalid numeric input!")
        except Exception as e:
            print("Unexpected error:", e)

main()
# Name: John G
# Assignment: Capstone Coding Project
# Reflection:
# What did you like about this assignment?
# I liked how it brought together what we learned throughout the semester. It was interesting to see how everything could be used to create a working banking system.
# What did you struggle with?
# I struggled with keeping track of the account balance between the different functions and formatting the transaction history and bank statement correctly.

# Explain in your own 100-150 words what you learned this
# semester and how your previous coding assignments helped
# prepare you for this project.

# Throughout this semester, I learned a lot about Python and how to put different parts of a program together.
# The earlier assignments helped me understand variables, calculations, and how to work with user input.
# The compound interest assignment helped me understand loops and interest calculations.
# The paint job assignment helped me understand how to organize code using functions and how to write information to a file.
# Learning about exception handling helped me understand how to prevent a program from crashing when invalid information is entered.
# The real estate assignment helped me understand how lists can store multiple values.
# Learning about string methods also helped me with formatting and handling user input. All of these assignments helped prepare me for the final project.


# Function to validate positive input
def PromptForInput(sPromptJG):
    while True:
        try:
            fAmountJG = float(input(sPromptJG))

            if fAmountJG > 0:
                return fAmountJG
            else:
                print("Enter a number that is > 0")

        except ValueError:
            print("Enter a number that is > 0")


# Function to deposit money
def Deposit(fBalanceJG, lstHistoryJG):
    fAmountJG = PromptForInput("Enter deposit amount: ")

    fBalanceJG = fBalanceJG + fAmountJG

    sTransactionJG = f"| {'Deposited:':<15} $ {fAmountJG:>12,.2f}                   |"
    lstHistoryJG.append(sTransactionJG)

    print(f"Deposit successful! New balance: $ {fBalanceJG:>12,.2f}")

    return fBalanceJG


# Function to withdraw money
def Withdraw(fBalanceJG, lstHistoryJG):
    fAmountJG = PromptForInput("Enter withdrawal amount: ")

    if fAmountJG > fBalanceJG:
        print("Insufficient funds.")
    else:
        fBalanceJG = fBalanceJG - fAmountJG

        sTransactionJG = f"| {'Withdrew:':<15} $ {fAmountJG:>12,.2f}                   |"
        lstHistoryJG.append(sTransactionJG)

        print(f"Withdrawal successful! New balance: $ {fBalanceJG:>12,.2f}")

    return fBalanceJG


# Function to display the current balance
def CheckBalance(fBalanceJG):
    print(f"Your current balance is: $ {fBalanceJG:>12,.2f}")


# Function to display transaction history
def TransactionHistory(lstHistoryJG):
    print("Transaction History:")

    if len(lstHistoryJG) == 0:
        print("No transactions.")
    else:
        print("+" + "-" * 51 + "+")

        for sTransactionJG in lstHistoryJG:
            print(sTransactionJG)

        print("+" + "-" * 51 + "+")


# Function to calculate and apply monthly interest
def InterestApplication(fBalanceJG, lstHistoryJG):
    if fBalanceJG == 0:
        print("Balance is 0. No interest will be calculated.")
    else:
        fRateJG = PromptForInput("Enter interest rate: ")

        fInterestJG = fBalanceJG * (fRateJG / 100 / 12)

        fBalanceJG = fBalanceJG + fInterestJG

        sTransactionJG = f"| {'Interest:':<15} $ {fInterestJG:>12,.2f}                   |"
        lstHistoryJG.append(sTransactionJG)

        print(f"Interest applied: {fInterestJG:>12,.2f}! New balance: $ {fBalanceJG:>12,.2f}")

    return fBalanceJG


# Function to create the bank statement text file
def ProduceStatement(fBalanceJG, lstHistoryJG):
    fileStatementJG = open("jgBankStatements.txt", "w")

    fileStatementJG.write("John G's Python Mini Banking System\n")

    if len(lstHistoryJG) > 0:
        fileStatementJG.write("Transaction History:\n")
        fileStatementJG.write("+" + "-" * 51 + "+\n")

        for sTransactionJG in lstHistoryJG:
            fileStatementJG.write(sTransactionJG + "\n")

        fileStatementJG.write("+" + "-" * 51 + "+\n")

    fileStatementJG.write(f"Number of transactions: {len(lstHistoryJG)}.\n")
    fileStatementJG.write(f"Ending Balance: {fBalanceJG:>12,.2f}\n")

    fileStatementJG.close()


# Main function
def main():
    fBalanceJG = 0.0
    lstHistoryJG = []
    sOptionJG = ""

    # Display the menu until the user chooses to exit
    while sOptionJG != "6":
        print("\nWelcome to John G's Python Mini Banking System")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. View Transaction History")
        print("5. Calculate and Apply Interest")
        print("6. Exit")

        sOptionJG = input("Choose an option (1-6): ").strip()

        if sOptionJG == "1":
            fBalanceJG = Deposit(fBalanceJG, lstHistoryJG)

        elif sOptionJG == "2":
            fBalanceJG = Withdraw(fBalanceJG, lstHistoryJG)

        elif sOptionJG == "3":
            CheckBalance(fBalanceJG)

        elif sOptionJG == "4":
            TransactionHistory(lstHistoryJG)

        elif sOptionJG == "5":
            fBalanceJG = InterestApplication(fBalanceJG, lstHistoryJG)

        elif sOptionJG == "6":
            ProduceStatement(fBalanceJG, lstHistoryJG)
            print("Thank you for using the banking system and Statement Generated. Goodbye!")

        else:
            print("Invalid option. Please enter a number from 1 to 6.")


main()

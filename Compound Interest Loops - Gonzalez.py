# Name: John G
# Assignment: Compound Interest Loops
# Reflection:  Share what you liked about this assignment 
# I enjoyed seeing the program work correctly after putting all the different parts together. I enjoyed seeing all the loops run. This was good practice. 
#              Share what you struggled with?
# I struggled with the indentation sensitivity again and the process portion took longer for me.
# 
# A for loop is when you know how many times to repeat something, while a while loop continues until its condition is no longer true.
# I used six loops for the program. Four while loops for inputs, one for loop for monthly balances, and one while loop for calculating the savings goal.

# Share exactly three things you learned on this assignment:

# 1. I learned how to make a program ask for input again when someone enters an invalid number.
# 2. I learned that Python is indeed a calculator too and can calculate savings goals.
# 3. I learned how to use loops in a program.



#1 Input

while True:
  try:
    fDepositJG = float(input("what is the original deposit amount"))
    if fDepositJG > 0:
        break
    else:
        print ("Deposit must be greater than zero.")
        
  except ValueError:
        print("Please enter a valid number.")

    

while True:
  try:
    fInterestRateJG = float (input ("what is the interest rate percentage?"))
    if fInterestRateJG > 0:
        break
    else:
        print ("Interest Rate must be greater than zero.")

  except ValueError:
        print ("Please enter a valid number.")
   



while True:
  try:
    iMonthsJG = int (input ("What is the number of Months?"))
    if iMonthsJG > 0:
        break
    else:
        print ("Number of months must be greater than zero.")

  except ValueError:
        print ("Please enter a valid number.")


while True:
  try:
    fSavingsGoalJG = float (input ("What is the goal amount?"))
    if fSavingsGoalJG >= 0:
        break
    else:
        print ("Goal must be zero or greater.")

  except ValueError:
        print ("Please enter a valid number.")

#Process

fMonthlyRateJG = fInterestRateJG / 100 / 12
fBalanceJG = fDepositJG

for iMonthJG in range(1, iMonthsJG + 1):

    fInterestJG = fBalanceJG * fMonthlyRateJG
    fBalanceJG = fBalanceJG + fInterestJG
    print(f"Month: {iMonthJG} Account Balance is: ${fBalanceJG:,.2f}")



# Savings Goal
fBalanceJG = fDepositJG
iGoalMonthsJG = 0

if fSavingsGoalJG > 0:
    while fBalanceJG < fSavingsGoalJG:
        fBalanceJG = fBalanceJG + (fBalanceJG * fMonthlyRateJG)
        iGoalMonthsJG = iGoalMonthsJG + 1
    print(f"Months to reach savings goal: {iGoalMonthsJG:,}")
    


        


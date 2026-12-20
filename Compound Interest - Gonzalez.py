# Name: John G
# Assignment: Compound Interest 
# Reflection:  Share what you liked about assignment
# What I enjoyed most about the assignment was the trial and error until I finally received the exact sample output as the example given to us. 
#              Share what you struggled with?
# I struggled with the entire assignment just as the last. I would say I get stuck on what to do next and I refer to past examples to remind me what is next, but it is clicking more. 
# Explain specifically how you used the Python Formatting options to align the output

# I used :,.2f to format the output

# Share exactly three things you learned on this assignment:

# 1. The question specifically only asked for the Future Value, so really, there was only one calculation to be completed.
# 2. I learned that the Compute section is needed to calculate the future value before displaying it.
# 3. I learned how to use the exponent operator from Chapter 2 in a real calculation.

#FV = Future Value 


#1 Input
fPVJG = float (input("what is the starting principal?"))
fRJG =  float (input("what is the annual interest rate ?"))
smJG =  int (input("how many times per year is the interest compounded ?"))
intJG = int(input("for how many years will the account earn interest ?"))

#2 Convert
fRJG = (fRJG / 100)

#3 Compute
fFVJG = fPVJG * (1 + fRJG / smJG) ** (smJG * intJG)

# 4. Output:

# 4.1 Format the future value with a comma and 2 decimal places:
print (f"At the end of {intJG} years you will have $ {fFVJG:,.2f}")




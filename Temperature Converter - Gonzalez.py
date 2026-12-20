# Name: John G
# Assignment: Temperature Converter  
# Reflection:  Share what you liked about assignment
# What I enjoyed most about the assignment was seeing the outputs.
#           Share what you struggled with?
# I struggled with this assignment as a whole, but luckily, the file from Joseph's SI session helped me get through it.
# 
# 
# Share exactly three things you learned on this assignment:

# 1. I learned that when working with this type of code (if statements), you must have indents & they have to align.
# 2. Although we have been using formatting already, after this assignment it is starting to click more.
# 3. I learned how to convert Fahrenheit to Celsius and Celsius to Fahrenheit.

print("John's Temp Converter:")

#Input

fTempJG = float(input("Enter a temperature:"))

sTempJG = input("Is the temp F for Fahrenheit or C for Celsius? ")

#Process
if sTempJG == "F" or sTempJG == "f":


    if fTempJG > 212:
        print("Temp can not be > 212")

    else:
        fCelsiusJG = (5.0 / 9) * (fTempJG - 32)
        print(f"The Celsius equivalent is: {fCelsiusJG:.1f}")


elif sTempJG == "C" or sTempJG == "c":

    if fTempJG > 100:
        print("Temp can not be > 100")

    else:
        fFahrenheitJG = ((9.0 / 5.0) * fTempJG) + 32
        print(f"The Fahrenheit equivalent is: {fFahrenheitJG:.1f}")


else:
    print("Enter a F or C")

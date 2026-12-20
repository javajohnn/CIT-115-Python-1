# Name: John G
# Assignment: Paint Job with Functions and Output Files
# Reflection: Share what you liked about assignment
# I enjoyed watching Python calculate the cost of a paint job and it matching the sample provided.
#              Share what you struggled with?
# I still struggle with fully understanding functions, it takes a while. Also, I was confused with input for this, but figured it out.
#           Explain in your own words what a function is and how to code and use one?
# A function is basically a block of code that can perform a specific task
# You create one using def and use it by calling its name and a function can receive/return values.
# In your own words share 2 reasons why you should code functions:

# 1. They allow you to reuse code instead of repeating it.
# 2. They help by keeping your code organized. 



import math


# Get and validate numeric input
def getFloatInput(sPromptJG):
    fValueJG = 0.0

    while fValueJG <= 0:
        try:
            fValueJG = float(input(sPromptJG))
            if fValueJG <= 0:
                print("Enter a number greater than zero.")
        except ValueError:
            print("Enter a valid number.")

    return fValueJG


# Calculate gallons of paint needed
def getGallonsOfPaint(fWallSpaceJG, fFeetPerGallonJG):
    iGallonsJG = math.ceil(fWallSpaceJG / fFeetPerGallonJG)
    return iGallonsJG


# Calculate total labor hours
def getLaborHours(fHoursPerGallonJG, iGallonsJG):
    fLaborHoursJG = fHoursPerGallonJG * iGallonsJG
    return fLaborHoursJG


# Calculate labor cost
def getLaborCost(fLaborHoursJG, fHourlyChargeJG):
    fLaborCostJG = fLaborHoursJG * fHourlyChargeJG
    return fLaborCostJG


# Calculate paint cost
def getPaintCost(iGallonsJG, fPaintPriceJG):
    fPaintCostJG = iGallonsJG * fPaintPriceJG
    return fPaintCostJG


# Determine the sales tax rate
def getSalesTax(sStateJG):
    if sStateJG == "CT":
        fTaxRateJG = .06
    elif sStateJG == "MA":
        fTaxRateJG = .0625
    elif sStateJG == "ME":
        fTaxRateJG = .085
    elif sStateJG == "NH":
        fTaxRateJG = 0.0
    elif sStateJG == "RI":
        fTaxRateJG = .07
    elif sStateJG == "VT":
        fTaxRateJG = .06
    else:
        fTaxRateJG = 0.0

    return fTaxRateJG


# Display the estimate and write it to a file
def showCostEstimate(iGallonsJG, fLaborHoursJG, fPaintCostJG,
                     fLaborCostJG, fTaxJG, fTotalCostJG, sLastNameJG):

    sOutputJG = f"Gallons of paint: {iGallonsJG}\n"
    sOutputJG += f"Hours of labor: {fLaborHoursJG:.1f}\n"
    sOutputJG += f"Paint charges: ${fPaintCostJG:,.2f}\n"
    sOutputJG += f"Labor charges: ${fLaborCostJG:,.2f}\n"
    sOutputJG += f"Tax: ${fTaxJG:,.2f}\n"
    sOutputJG += f"Total cost: ${fTotalCostJG:,.2f}\n"

    print(sOutputJG, end="")

    # Create the customer's output file
    sFileNameJG = sLastNameJG + "_PaintJobOutput.txt"
    outfileJG = open(sFileNameJG, "w")
    outfileJG.write(sOutputJG)
    outfileJG.close()

    print(f"File: {sFileNameJG} was created.")


def main():

    # Input
    fWallSpaceJG = getFloatInput("Enter wall space in square feet: ")
    fPaintPriceJG = getFloatInput("Enter paint price per gallon: ")
    fFeetPerGallonJG = getFloatInput("Enter feet per gallon: ")
    fHoursPerGallonJG = getFloatInput("How many labor hours per gallon: ")
    fHourlyChargeJG = getFloatInput("Labor charge per hour: ")

    sStateJG = input("State job is in: ").upper()
    sLastNameJG = input("Customer Last Name: ")

    # Calculations
    iGallonsJG = getGallonsOfPaint(fWallSpaceJG, fFeetPerGallonJG)
    fLaborHoursJG = getLaborHours(fHoursPerGallonJG, iGallonsJG)
    fLaborCostJG = getLaborCost(fLaborHoursJG, fHourlyChargeJG)
    fPaintCostJG = getPaintCost(iGallonsJG, fPaintPriceJG)
    fTaxRateJG = getSalesTax(sStateJG)

    fTaxJG = (fPaintCostJG + fLaborCostJG) * fTaxRateJG
    fTotalCostJG = fPaintCostJG + fLaborCostJG + fTaxJG

    # Output
    showCostEstimate(iGallonsJG, fLaborHoursJG, fPaintCostJG,
                     fLaborCostJG, fTaxJG, fTotalCostJG, sLastNameJG)


main()

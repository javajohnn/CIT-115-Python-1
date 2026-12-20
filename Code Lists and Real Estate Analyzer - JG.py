# Name: John G
# Assignment: Code Lists and Real Estate Analyzer
# Reflection:
# Share what you liked about this assignment:
# I liked learning how to use lists to store multiple values and perform calculations with them.

# Share what you struggled with:
# I had trouble with understanding how to calculate the median for an odd or even number of values.

# Explain what a list is and how it works:
# A list allows you to store multiple values in one variable. You can add, remove, sort, and access values in a list. 

# Give an example of how a list could be used in a previous project:
# We could have used a list in the compound interest assignment to store account balances for each month. 




# Function to get and validate numeric input
def getFloatInput(sPromptJG):
    while True:
        try:
            fValueJG = float(input(sPromptJG))

            if fValueJG > 0:
                return fValueJG
            else:
                print("Input a number that is greater than 0.")

        except ValueError:
            print("Input a number that is greater than 0.")


# Function to calculate the median
def getMedian(listSalesJG):
    iCountJG = len(listSalesJG)
    iMiddleJG = iCountJG // 2

    # Check if the number of entries is odd or even
    if iCountJG % 2 == 1:
        fMedianJG = listSalesJG[iMiddleJG]
    else:
        fMedianJG = (listSalesJG[iMiddleJG] + listSalesJG[iMiddleJG - 1]) / 2

    return fMedianJG


# Main function
def main():

    # Create an empty list for property sales
    listSalesJG = []

    # Get property sales values from the user
    while True:
        fSalesPriceJG = getFloatInput("Enter property sales value: ")
        listSalesJG.append(fSalesPriceJG)

        # Validate the user's Y or N response
        sContinueJG = input("Enter another value Y or N:").upper()

        while sContinueJG != "Y" and sContinueJG != "N":
            sContinueJG = input("Enter another value Y or N:").upper()

        if sContinueJG == "N":
            break

    # Sort the list from smallest to largest
    listSalesJG.sort()

    # Display each property sales value
    iPropertyJG = 1

    for fSalesPriceJG in listSalesJG:
        print(f"Property {iPropertyJG} $ {fSalesPriceJG:>12,.2f}")
        iPropertyJG += 1

    # Calculate the sales analytics
    fMinimumJG = min(listSalesJG)
    fMaximumJG = max(listSalesJG)
    fTotalJG = sum(listSalesJG)
    fAverageJG = fTotalJG / len(listSalesJG)
    fMedianJG = getMedian(listSalesJG)
    fCommissionJG = fTotalJG * .03

    # Display the results
    print(f"Minimum:    $ {fMinimumJG:>12,.2f}")
    print(f"Maximum:    $ {fMaximumJG:>12,.2f}")
    print(f"Total:      $ {fTotalJG:>12,.2f}")
    print(f"Average:    $ {fAverageJG:>12,.2f}")
    print(f"Median:     $ {fMedianJG:>12,.2f}")
    print(f"Commission: $ {fCommissionJG:>12,.2f}")


# Call the main function
main()

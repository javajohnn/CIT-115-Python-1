
# Name: John G
# Assignment: Grade Analyzer
# Reflection: Share what you liked about assignment
# What I enjoyed most about the assignment was seeing how long code can be. This was the longest assignment so far and I was skeptical, but it worked. 
#              Share what you struggled with?
# I struggled with the indentations the most. I received error after error and was unable to run the program.
# I've read before once your code is not working, do not change anything and that is what I did.
# I am not too sure how I got it to work, but I played around with the indentation over and over until it worked. 

# Share exactly three things you learned on this assignment:

# 1. I learned how to use logical operators like "and or" in conditions.
# 2. I learned how to use if, elif, and else statements in a program.
# 3. I learned how to compare test scores to find the lowest grade.


# Input

sNameJG = input("Name of person that we are calculating the grades for: ")

iTest1JG = int(input("Test 1: "))
iTest2JG = int(input("Test 2: "))
iTest3JG = int(input("Test 3: "))
iTest4JG = int(input("Test 4: "))

# Process

if iTest1JG < 0 or iTest2JG < 0 or iTest3JG < 0 or iTest4JG < 0:
    print("Test scores must be greater than 0")

else:
    sDropJG = input("Do you want to drop the lowest grade? (Y/N): ")

    if sDropJG != "Y" and sDropJG != "N":
        print("Enter Y or N to Drop the Lowest Grade.")

    elif sDropJG == "Y":

        if iTest1JG <= iTest2JG and iTest1JG <= iTest3JG and iTest1JG <= iTest4JG:
            fAvgJG = (iTest2JG + iTest3JG + iTest4JG) / 3

        elif iTest2JG <= iTest1JG and iTest2JG <= iTest3JG and iTest2JG <= iTest4JG:
            fAvgJG = (iTest1JG + iTest3JG + iTest4JG) / 3

        elif iTest3JG <= iTest1JG and iTest3JG <= iTest2JG and iTest3JG <= iTest4JG:
            fAvgJG = (iTest1JG + iTest2JG + iTest4JG) / 3

        else:
            fAvgJG = (iTest1JG + iTest2JG + iTest3JG) / 3

    elif sDropJG == "N":
        fAvgJG = (iTest1JG + iTest2JG + iTest3JG + iTest4JG) / 4

    if sDropJG == "Y" or sDropJG == "N":
        if fAvgJG >= 97:
            sGradeJG = "A+"
        elif fAvgJG >= 94:
            sGradeJG = "A"
        elif fAvgJG >= 90:
            sGradeJG = "A-"
        elif fAvgJG >= 87:
            sGradeJG = "B+"
        elif fAvgJG >= 84:
            sGradeJG = "B"
        elif fAvgJG >= 80:
            sGradeJG = "B-"
        elif fAvgJG >= 77:
            sGradeJG = "C+"
        elif fAvgJG >= 74:
            sGradeJG = "C"
        elif fAvgJG >= 70:
            sGradeJG = "C-"
        elif fAvgJG >= 67:
            sGradeJG = "D+"
        elif fAvgJG >= 64:
            sGradeJG = "D"
        elif fAvgJG >= 60:
            sGradeJG = "D-"
        else:
            sGradeJG = "F"

        # Output
        print(f"{sNameJG} Average: {fAvgJG:.1f}")
        print(f"Letter Grade: {sGradeJG}")

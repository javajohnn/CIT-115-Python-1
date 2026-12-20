# Name: John G
# Assignment: Planetary Weights
# Reflection:  Share what you liked about assignment
# What I enjoyed most about the assignment was seeing how it comes down to consistency & you just have to insert correct varible / constant names, but the code is the same
#              Share what you struggled with?
# I struggled with the entire assignment as a beginner, mainly with formatting
# Explain specifically how you used the Python Formatting options to align the output

# I used :10,.2f to format the output

# Share exactly three things you learned on this assignment:

# 1. Python is extremely case sensitive
# 2. Constants never change while variables can change
# 3. F strings insert variables & make coding easier

#Named Constant
fMERCURY = .38
fVENUS = .91
fMOON = 0.165
fMARS = 0.38
fJUPITER = 2.34
fSATURN = 0.93
fURANUS = 0.92
fNEPTUNE = 1.12
fPLUTO = 0.066

#1. Input
sNameJAG = input("Input name: ")

#2. Convert:
fWeightJAG = float ( input (f"{sNameJAG} what is your weight:"))
                         
                         
# 3. Compute
fWeight_On_MercuryJAG = fWeightJAG *fMERCURY
fWeight_On_VenusJAG = fWeightJAG *fVENUS
fWeight_On_MoonJAG = fWeightJAG *fMOON
fWeight_On_MarsJAG = fWeightJAG *fMARS
fWeight_On_JupiterJAG = fWeightJAG *fJUPITER
fWeight_On_SaturnJAG = fWeightJAG *fSATURN
fWeight_On_UranusJAG = fWeightJAG *fURANUS
fWeight_On_NeptuneJAG = fWeightJAG *fNEPTUNE
fWeight_On_PlutoJAG = fWeightJAG *fPLUTO


# 4. Output:

# 4.1 Convert fWeight to a string with formatting and column that is 10 characters with 2 decimal points:
print (f"Mercury: {fWeight_On_MercuryJAG:10,.2f}")
print (f"Venus: {fWeight_On_VenusJAG:10,.2f}")
print (f"Moon: {fWeight_On_MoonJAG:10,.2f}")
print (f"Mars: {fWeight_On_MarsJAG:10,.2f}")
print (f"Jupiter: {fWeight_On_JupiterJAG:10,.2f}")
print (f"Saturn: {fWeight_On_SaturnJAG:10,.2f}")
print (f"Uranus: {fWeight_On_UranusJAG:10,.2f}")
print (f"Neptune: {fWeight_On_NeptuneJAG:10,.2f}")
print (f"Pluto: {fWeight_On_PlutoJAG:10,.2f}")












      

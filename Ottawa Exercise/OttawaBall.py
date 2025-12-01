"""
OttawaBall.py

Small utility script to list ball diamond facility records from a CSV file
based on the type of field the user requests (softball, baseball or t-ball).

This file is intentionally simple and interactive (uses input()). It does
the following:
    - prints the script's current working directory and files (helpful for
        debugging or verifying the CSV file location)
    - asks the user which field types they want to include
    - reads the CSV file 'Files\Ottawa_Ball_Diamonds.csv' and prints matching
        facility IDs and field names for rows whose field type matches the
        user's choices

Notes:
    - The script assumes the CSV file is present in the local 'Files' folder.
    - The script is case-insensitive for matching field types.
    - No external libraries are required beyond the Python standard library.
"""

import os
import csv

# Debug / info output so the person running the script can quickly see
# where we are and which files are present. This is useful when running
# the script from different folders or IDEs.
print("CWD:", os.getcwd())
print("FILES HERE:", os.listdir())

# User-facing messages and error texts (kept as variables so they are easy
# to locate and update in one place).
Question = ("What type of fields do you want to list (i.e Softball, Baseball or T-Ball): ")
notInListError = ("Your input is not one of the acceptable fields (i.e Softball, Baseball or T-Ball)")
alreadyInputtedError = ("Your input has already been entered before")

# Valid choices that the user can request. These are normalized to lowercase
# before comparing against the user's input so matching is case-insensitive.
validFieldTypes = ["softball", "baseball", "t-ball"]

# Placeholder (not used directly later) to show where accepted inputs would
# be stored if required elsewhere. The function below returns a list of
# valid choices, which is captured into `validUserWant`.
userValidFieldTypes = []

def compareUserInputToList(error1, error2, question, List):
    """
    Interactive helper that repeatedly asks the user to enter field types
    until they stop or all valid options have been selected.

    Parameters:
      error1 (str): message printed when user enters an invalid option
      error2 (str): message printed when user re-enters a choice already made
      question (str): the prompt shown to the user for each selection
      List (list): list of allowed selections (all expected to be lowercase)

    Returns:
      list: user's selected valid choices (lowercase strings)

    Behavior details:
      - The function normalizes user input via .lower() so matching is
        case-insensitive.
      - If the user selects a valid option that hasn't been chosen yet,
        it is added to the result list.
      - After each successful choice (unless all choices are already
        selected), the function asks the user if they want to add another.
      - The function expects a 'y' or 'n' response when asking to continue.
        Note: the check `anotherOne not in 'yn'` validates that the first
        character is either 'y' or 'n' but will also accept inputs like
        'yes' or 'no' because it examines membership in the string 'yn'.
        This keeps the original script behavior while still validating input.
    """

    validUserWants = []
    userWantsToInputAnotherField = True

    while True:
        # stop if user said 'no' to entering another or if they already
        # selected all possible valid choices
        if userWantsToInputAnotherField == False or len(validUserWants) >= len(List):
            break

        # ask user to enter one of the valid options
        userInput = input(question).lower()

        # new valid selection, add it
        if userInput in List and userInput not in validUserWants:
            validUserWants.append(userInput)

            # if there are more options available, ask whether to continue
            if len(validUserWants) < len(List):
                anotherOne = input("Do you want to enter another field: ").lower()

                # keep prompting until we get a 'y' or 'n' (or a word starting
                # with those letters) - mirrors original script behavior
                while anotherOne not in 'yn':
                    print("Invalid Input - Enter y for yes or n for no, nothing else is valid")
                    anotherOne = input("Do you want to enter another field: ").lower()

                if anotherOne == "y":
                    userWantsToInputAnotherField = True
                elif anotherOne == "n":
                    userWantsToInputAnotherField = False

        # entered value not in the list of allowed choices
        elif userInput not in List:
            print(error1)

        # user re-entered a value they already provided
        elif userInput in validUserWants:
            print(f"{error2}:{userInput.lower()}")

    return validUserWants

# Ask the user which field types they want to see and get a list of valid choices
validUserWant = compareUserInputToList(notInListError, alreadyInputtedError, Question, validFieldTypes)



# Read the CSV of ball diamonds. For each row, check if column index 3
# (the field type) matches any of the user's selected types. If it does,
# print the facility id (column index 2) and field name (column index 5).
with open("Ottawa Exercise\\Files\\Ottawa_Ball_Diamonds.csv", newline="") as csvFile:
    reader = csv.reader(csvFile)
    count = 0

    # iterate over every row in the CSV and print rows that match the user's
    # requested field types
    for row in reader:
        # row[3] is expected to be the field type (e.g., softball, baseball)
        if row[3].lower() in validUserWant:
            count += 1
            print(f"{count}.FACILITY ID:{row[2]}, FIELD_NAME:{row[5]}")
            # kept commented print to mirror original debug/inspect intent
            # print(value)
#import csv
# import os
# #check if file exsi
# fileFoundBool = os.path.exists("Files\\Ottawa_Ball_Diamonds_With_Headings.csv")
# print(fileFoundBool)

#fileName="Files\\Ottawa_Ball_Diamonds_With_Headings.csv"
#accessmode="r"
Question=("What type of fields do you want to list (i.e Softball, Baseball or T-Ball): ")
notInListError=("Your input is not one of the acceptable fields (i.e Softball, Baseball or T-Ball)")
alreadyInputtedError=("Your input has already been entered before")
#OttawaBaseball=open(fileName, accessmode)
validFieldTypes=["softball","baseball","t-ball"]
userValidFieldTypes=[]

def compareUserInputToList(error1,error2,question,List):
    validUserWants=[]
    userWantsToInputAnotherField=True
    while True:
        if userWantsToInputAnotherField==False or len(validUserWants)>=len(List):
            break
        userInput=input(question).lower()
        if userInput in List and userInput not in validUserWants:
            validUserWants.append(userInput)
            if len(validUserWants)<len(List):
                anotherOne=input("Do you want to enter another field: ").lower()
                while anotherOne not in 'yn':
                    print("Invalid Input - Enter y for yes or n for no, nothing else is valid")
                    anotherOne=input("Do you want to enter another field: ").lower()
                if anotherOne=="y":
                    userWantsToInputAnotherField=True
                elif anotherOne=="n":
                    userWantsToInputAnotherField=False
        elif userInput not in List:
            print(error1)
        elif userInput in validUserWants:
            print(f"{error2}:{userInput.lower()}")
  return validUserWants

validUserWant=compareUserInputToList(notInListError,alreadyInputtedError,Question,validFieldTypes)

for ball in validUserWant:
  for letter in ball:
    print(letter,end="")
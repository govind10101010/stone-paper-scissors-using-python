import random

'''

1 = Stone
-1 = Paper
0 = scissors

'''
computer = random.choice([1, -1, 0])
youstr = input("Enter you value :" )
yourDict = {"st" : 1, "pa" : 0, "sc" : -1}
reverseDict = {1 : "Stone", 0 : "Paper", -1 : "Scissors"}

you = yourDict[youstr]
 
print(f"You chose {reverseDict[you]}\nComputer chose {reverseDict[computer]}")


if(computer == you):
    print("It's draw!")

else:
    if(computer == 1 and you == -1):
     print("You Lose!")

    elif(computer == 1 and you == 0):
     print("You Win!")

    elif(computer == -1 and you == 1):
     print("You Win!")

    elif(computer == -1 and you == 0):
     print("You Lose!")
    
    elif(computer == 0 and you == 1):
     print("You Lose!")

    elif(computer == 0 and you == -1):
     print("You Win!")

    else:
      print("Something went wrong")


# OR
# if((computer - you) ==m-1 or (computer - you) == 2):
#  print("You lose!")
# else:
# print("You Win!")
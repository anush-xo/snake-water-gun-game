# Snake Water Gun Game

'''
Snake : 1
Water : -1
Gun   : 0
'''


import random
computer = random.choice( [1 , -1 , 0])

youstr = input("Enter Your choice : ")
youlist = {"s" : 1 ,"w" : -1 , "g" : 0}
you = youlist[youstr]
print("Computer chose:", computer)

if(computer == -1 and you == 1):
    print("You WIN !")

elif(computer == -1 and you == 0):
    print("You LOSE !")

elif(computer == 0 and you == -1):
    print("You WIN !")

elif(computer == 1 and you == -1):
    print("You LOSE !")

elif(computer == 0 and you == 1):
    print("You LOSE !")

elif(computer == 1 and you == 0):
    print("You WIN !")

elif(computer == you):
        print("Match Draw !")

else:
     print("Something Went Wrong")    
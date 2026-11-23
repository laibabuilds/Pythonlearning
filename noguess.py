import random
Cnumber=random.randrange(1,101)
userInput=int(input("enter your number:-..."))
if userInput > Cnumber:
    print("computer number", Cnumber)
    print("your guessing number is too high")
elif Cnumber>userInput:
    print("Computer number" , Cnumber)
    print("your guessing number is too low")
else:
    print("Computer number", Cnumber)
    print("ypur guessing number is equal")
    


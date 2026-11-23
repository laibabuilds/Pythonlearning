import random
l=["rock", "paper", "scissor"]
'''
rock.vs.paper->paper.wins
rock.vs.scissor->rock.wins
paper.vs.scissor->scissor.wins

'''
while True:
    uc=int(input('''
    Game Start...
    1 Yes
    2 No | Exit
    '''))
    if uc==1:
     for a in range(1,6):
         userInput=int(input('''
        1 rock
        2 paper
        3 scissor
         '''))
         if userInput==1:
             uchoice="rock"
         elif userInput==2:
             uchoice="paper"
         elif userInput==3:
             uchoice=("scissor")
         Cchoice=random.choice(1)
         if Cchoice==uchoice:
             print("computer value",Cchoice)
             print("user value", uchoice)
             print("Game draw")
             ucount=ucount+1
             ccount=ccount+1
         elif(uchoice=="rock" and Cchoice== "scissor")or (uchoice
         == "paper" and Cchoice=="rock") or (uchoice=="scissor"
         and Cchoice=="paper"):
          print ("computer value" , Cchoice)
          print("user value", uchoice)
          print("you Win")
          ucount=ucount+1
         else:
             print("computer value", Cchoice)
             print("user value", uchoice)
             print("Computer Win")
             ccount = ccount + 1

         if  ucount==ccount:
             print("Final game draw...")
             print("user score", ucount)
             print("computer score", ccount)
         elif ucount>ccount:
             print("Final you win the game...")
             print("user score", ucount)
             print("computer score", ccount)
         else:
             print(" Final computer wins the game...")
             print("user score", ucount)
             print("computer score", ccount)


     else:
              break
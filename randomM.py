#randint.. it generates a random number
import random
n=random.randint(2,9)
print(n) #generates any random no between 2 nd 9

n1=random.randrange(5,7)
print(n1) #kch b print hoga expect second value which is 7

#randomchoice
l=[10,60,80,40]
lc=random.choice(l)
print(lc)

r=random.random()
print(r)

l=[20,30,40,50]
random.shuffle(l)
print(l)

u=random.uniform(7,9) #float k andr 3 sa 9 k bech random value mily gi
print(u)


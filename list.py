#list is mutable
#present by[] and contain multiple data
l=[1,2,5,7,9,"heyyyy"]
print(l[3],l[5])
print(l[0:2])
print(l[1: :2])
print(l[1:])
print(l[-2: :-4])

#list iteration
li=[1,2,4,7,9,0,5]
t=len(li)
for a in range (t):
    print(li[a])

# another way of iteration
for a in li:
    print(a)

#list comperhension... it is an efficient and comperhensive way to create the list
l=[]
for a in range(1,100):
    print(a)

l=[] #list  ko append kia through normal formula
for a in range(1,201):
 l.append(a)
 print(l)

 n=[m for m in range(1,101)] #here we append the list using list comprehension
 print(n)

 


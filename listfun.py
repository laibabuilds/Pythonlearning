#del,pop,remove,clear
#del function
l=[12,78,9,0,5,3]
del l [3]  #index 3 p pri value ko dlt kr da ga
print(l)

#pop function #0 index p pri value pop ho jy gi
l.pop(0)
print(l)

#remove function
l.remove(9) # y function value  k through remove krta index k through ni
print(l)

#clear function
#pori list ko clear kr deta ha
#l.clear()
#print(l)

#function for update element of list
#insert
#append
#extend

l=[10,80,79,45,23]
l.insert(0,5) #0 index p pri value ko 5 sa replace kry gi
print(l)

#append ,list m agy ki side data jorta ha
l.append(40)
print(l)

#extend list k andr value ko jorta h
li=[5,9,0,3,1,6]
n=[10,88,90]
li.extend(n)
print(li)

#count function,,, y batata koe value kitni bar ae jis value k povhain k usy count kr k bty ga
l=[9,7,8,4,5,1,3,2,0,1,9]
n=l.count(9)
print(n)

#max function list m pri hoe values m sa maximum value deta h
m=max(l)
print(m)

#min function list m pri hoe minimum value ko show kry ga
c=min(l)
print(c)

#sort function arrange kry ga data ko like phly 0,1,2 asy sequence m agr wo hun gy list m tu phr
l.sort()
# reverse function
l.reverse() #answer ko reverse krta like ohly bra phr chota phr us sachota
print(l)

#zip function
#ek list ko dosri list k saath print krti h
# dono lists m element equall hony chai agr ek ma zda hon gy tu wo extra ko print nhi karwaya ga
li=[6,8,0,9,4,2,1]
l1=[78,99,00,4,8,1,8]
for a,b in zip(li,l1):
    print(a,b)


    #convert string to a list
n=input("enter a value here:-")
print(n)
l=n.split()# split kry gi or string ko list m cinvert kry gi
print(l)




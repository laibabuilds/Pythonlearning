#arithmetic operators
a=30
b=10
print(a+b) #add
print(a-b) #sub
print(a*b) #multiplication
print(a/b) #divion
print(a%7)
print(b%3) #modulas
print(10//3) #floor division
print(3**2) #squring

#Assignment operator...these are used to assign the value

x=15
print(x)
x=x+10
print(x)
x+=15
print(x)
y=66
y=y-10
print(y)
y-=26
print(y)

#comparison operator

a=29
b=29
print(a==b) #equal to operator
print(a!=b) #not aqual to
print(x>y) #greater than
print(x<y) #less than
print(x>=y) #greater than equal
print(x<=y) #less than equal

#logical operators
x=50
y=20
print(x==50 and y>x) # and operation..when all the condition ture the result is true if one condtion false it retruns false
print(x!=y and x>y)

print(x==y or x>90 or y==20) #or operation..if one from all condotion is true the result is true

print( not x==y) #not operation..reverse the result

#membership operator
a="faiba " #in operator
print('i' in a)
print('s' in a)

d="layba" # not in operator
print('f'not in d)
print('y' not in d)

#identity operator this is.. is or is not operator
y=10
z=10
print(y is z,y==z)
print (y is not z,y!=z)

#bitwise operator
a=15
b=20
print(bin(a)) #bin is used to find the binary of any value
print(bin(b))
print(bin(a&b),a&b) #and operation
print(bin(a|b),a|b) #or operation
print(bin(a^b),a^b) #xoR operation


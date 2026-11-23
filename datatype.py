# mutable objects can chnage their state and content but immutable objects cannot
a=10
print(a,type(a)) # by using type function we can find the datatype
b=7.8
print(b,type(b))
c="fayba"
print(c,type(c))

l=[8,9.9,"hey "]
print(l,type(l)) #list

t=(90,90.1,30.5,"yours")#tuple
print(t,type(t))

s={90,90.1,30.5,"baby"} #set
print(s,type(s))
#dictionary
d={
    'course_name':'programming',
    'course_duration':'20days'
}
print(d,type(d))



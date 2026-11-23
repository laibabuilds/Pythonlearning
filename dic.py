d={
   'name' :'python',
    'fees':'7000',
    'duration':'3months'
}
for n in d:
    print(d[n])

#dictionary functions
#get()
#keys
#values
#items
#del
#pop
#dict
#update
#clear
d={
   'course' :'python',
    'fees':'7000',
    'duration':'3months'
}
c=d.get('course')
print(c)

for a in d.keys():
    print(a)

for a in d.values():
    print(a)

for a,b in d.items():
    print(a,b)

del d['fees']
print(d)

d.pop('duration')
print(d)

d=dict(name='python',fees=7000)
print(d)

d.update({'fees':9000})
print(d)



#nested dictionary
course={
    'php':{'duration':'3 months','fees':15000},
    'javascript':{'duration':'2 months','fees':10000},
    'python':{'duration':'1 month','fees':12000},
}

print(course['php'],['fees'])

for k,v in course.items():
    print(k,v['duration'],v['fees'])






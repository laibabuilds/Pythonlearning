#lower() function of string
a="im Layba shahzadi,from Europe"
n=a.lower()
print(n)

#upper() function
n=a.upper()
print(n)

#title() function
n=a.title()
print(n)

#capital() function
n=a.capitalize()
print(n)

#find() function
print(a.find("y")) # it will give the index number of required char
print(a.find('z',3)) #here starting is starts with 3  index instead of zero
print(a.find('k')) # in our sting if char isnt availble it shows -1 index

#index function
# the index fun also gives the index number
#but if we find the char which is not in the string
#its gives error instead of -1 index ,this only diff btween index and finf function
print(a.index('f'))
#print(a.index('n'))

#isalpha fun
b="helloguys"
print(b.isalpha()) #sting alphabate ki hogi tu answeer true ay ga

#isdigit function
c="1234456"
print(c.isdigit()) # sting digits ki hogi bs tu phr hi true ay gga ans

#isalnum fun
d="hello@2345"
print(d.isalnum()) # string m bs alphbate andigit hun tabi ture hogabagr koe or specail character hogi tu false ay ga

 #format in string


 a="hello {} i hope all {} well".format("everyone","doing");
 b="hello {2} i hope all {1} well".format("everyone", "doing");
 c="hello {x} i hope all {y} well".format(x="everyone",y="doing");




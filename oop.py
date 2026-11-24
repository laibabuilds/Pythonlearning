class DemoClass:
    a=10
demoobject=DemoClass()
print(demoobject.a)

#methods of oop

class MyClass:
 a=10
 def showvalue(self):
     self.c=self.a*self.a
     print(self.c)

     def showvalue1(self):
         print("welcome to python world")

     obj=MyClass()
     obj.showvalue()
     obj.showvalue1()

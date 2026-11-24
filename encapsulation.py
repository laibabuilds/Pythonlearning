class Student:
    def init (self):
        self. name=""
    def getname(self):
        return self. name
    def setname(self,name):
        self. name=name

obj=Student()
obj.setname("testing")
name=obj.getname()
print(name)
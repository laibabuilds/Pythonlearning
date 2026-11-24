#overloading
class Area:
    def find_area(self, x=None, y=None):
        if x!=None and y!=None:
            print(x*y)
        elif x!=None:
            print(x*x)
        else:
            print("Nothing")

obj1 = Area()
obj1.find_area()        # will print Nothing
obj1.find_area(10)      # will print 100 (area of square)
obj1.find_area(10,20)   # will print 200 (area of rectangle)

#overriding
class A:
    def showData(self):
        print("I m in A class")

class B(A):
    def showData(self):
        print("I m in B class")

obj = B()
obj.showData()  # Output: I m in B class


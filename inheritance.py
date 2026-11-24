class A:
    def displayA(self):
        print("welcome to programming A")

class B:
    def displayB(self):
        print("welcome to programming B")

class C(A,B):
    def displayC(self):
        print("welcome to programming C")

obj=C()
obj.displayA()
obj.displayB()
obj.displayC()




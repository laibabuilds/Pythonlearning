class bikeShop:

    def __init__(self,stock):
        self.stock=stock

    def displayBike(self):
        print("Total Bikes",self.stock)

    def rentForBike(self,q):

        if q<=0:
            print("Enter the postive value or greater then zero")
        elif q>self.stock:
            print("Enter the Value (less then stock)")
        else:
            print("Total Prices",q*100)
            print("Total Bikes",self.stock)

while True:
    obj = bikeShop(100)
     uc = int(input('''
        1 Display Stocks
        2 Rent a Bike
        3 Exit
            '''))

            if uc == 1:
                obj.displayBike()
            elif uc == 2:
                n = int(input("Enter The Qty:---"))
                obj.rentForBike(n)
            else:
                break
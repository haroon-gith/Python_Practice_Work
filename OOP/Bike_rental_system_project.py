class BikeShop:
    def __init__ (self,stock):
        self.stock=stock
    def displayBike(self):
        print("Total bikes are...",self.stock)
    def RentforBike(self,q):
        if q<=0:
            print("Please Enter the positive value or greater than zero")
        elif q>self.stock:
            print("Please Enter the value less than the available quantity")
        else:
            a= self.stock-q
            print("Total price is....",q*10)
            print("Total available bikes are...",a)
obj=BikeShop(100)
while True:
    uc=(input("""
1. Display total Bikes__
2. Rent for a Bikes __
3. Exit
"""))
    if uc=="1":
        obj.displayBike()
    elif uc=="2":
        x=int(input("Enter the bikes quantity you want..."))
        obj.RentforBike(x)
    else:
        break
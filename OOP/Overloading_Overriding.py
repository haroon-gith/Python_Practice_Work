# Overloading
class Area:
    def find_area(self,x=None,y=None):
        if x !=None and y !=None:
            print(f"Area of Rectangle is {x*y}")
        elif x !=None:
            print(f"Area of Square is {x*x}")
        else:
            print("Nothing Found")
obj=Area()
obj.find_area(10)
obj.find_area(10,20)
obj.find_area()

# class Percentage:
#     def find_percentage(self,x,y):
#         a = y*100/x
#         print(f"Your percentage is {a:.2f}%")

# x = int(input("Enter your Total marks"))
# y = int(input("Enter Your Obtained marks"))
# obj = Percentage()
# obj.find_percentage(x,y)

# class Percentage:
#     def find_percentage(self):
#         x = int(input("Enter your Total marks"))
#         y = int(input("Enter Your Obtained marks"))
#         a = y*100/x
#         print(f"Your percentage is {a:.2f}%")

# obj = Percentage()
# obj.find_percentage()

# Overriding
class A:
    def show(self,x):
        print("Hello",x)
class B(A):
    def show(self,x):
        super().show(x)
        print("Hello 2")
obj=B()
obj.show(30)
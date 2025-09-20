class Demo:
    def __init__(self):
        print('Pakistan Zindabad')
    def input (self):
        self.a = int(input('Enter your total marks:'))
        self.b = int(input('Enter your obtained  marks:'))
        self.b = int(input('Enter your obtained  marks:'))
        self.b = int(input('Enter your obtained  marks:'))
    def percentage (self):
        print(f"your percentag is {self.b*100/self.a:.2f}%")
    def sum (self,a,b):
        print(a+b)
obj= Demo()
obj.input()
obj.percentage()
obj.sum(20,20)
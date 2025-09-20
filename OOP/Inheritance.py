# Single Inheritance
# class Employee:
#     def Name(self):
#         self.a= input('Enter Your name please:')
# class ID(Employee):
#     def UserId(self):
#         self.a = int(input('Enter your account id please:'))
# obj= ID()
# obj.Name()
# obj.UserId()

# Multilevel Inheritance
# class Employee:
#     def Name(self):
#         self.a= input('Enter Your name please:')
# class ID(Employee):
#     def UserId(self):
#         self.a = int(input('Enter your account id please:'))

# class Salary(ID):
#     def Income (self):
#         self.a = int(input("Please Enter Your salary:"))
# obj= Salary()
# obj.Name()
# obj.UserId()
# obj.Income()

# Multiple Inheritance
class Employee:
    def Name(self):
        self.name= input('Enter Your name please:')
class ID():
    def UserId(self):
        self.Id = (input('Enter your account id please:'))

class Salary(ID,Employee):
    def Income (self):
        self.income =int(input("Please Enter Your salary:"))
        if self.income<=25000:
            print("You are at begginer level salary")
        else:
            print('Please increase your salary')
obj= Salary()
obj.Name()
obj.UserId()
obj.Income()

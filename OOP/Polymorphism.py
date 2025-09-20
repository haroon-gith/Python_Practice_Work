# Function Overloading (Jis ke andar ik function hu likin wo different kaam kr sakta hu jis trha ke kisi b function ke andr koi b parameters pass kr sakte he )

# class student:
#     def info(self,name=""):
#         # self.name = name
#         print('Hello how are you bro'+ name)
# obj= student()
# obj.info()
# obj.info("Haroon")


# class student:
#     def __init__(self,name):
#         self.name= name
#         print("Hello how are you bro!")
# obj = student("Haroon")
# print(obj.name)


# class student:
#     def __init__(self,name):
#         self.name= name
#     def info(self):
#         print("Hello how are you bro!")
# obj = student("Haroon")
# obj.info()
# print(obj.name)


# Function overwriting

class test1:
    def display (self):
        print('Hello how are you bro !')

class test2(test1):
    def display(self):
        super().display()
        print("I am fine ")

obj= test2()
obj.display()

# Super function tb use hota he jb hm parent class ko inherit krte he child class me or dono me same name ka function tu child class override kr deta he parent class ko or apna hi function ke andar jo kuch hu wo print kr deta he to super function is liye istamal hota he ke parent class ke same funciton ko b use kr sakte he 


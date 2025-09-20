# a = 'Hello how are you'

# for x in range(6):
#     x+=1
#     print(a)

# def simplefunction():
#     print('Hello how are you')
# simplefunction()
# simplefunction()

# def Percentage():
#     a=int(input('Enter your obtain marks'))
#     b=int(input('Enter your total marks'))
#     return(a*100/b)
# print(f'Your percentage is {Percentage()}')

# def sum(a,b,d):
#     c = a+b+d
#     return c

# x=int (input('Enter the first number'))
# y=int (input('Enter the second number'))
# z=int (input('Enter the Third number'))

# print(sum(x,y,z))

# def sum(a,b,d=22):
#     c = a+b+d
#     return c

# x=int (input('Enter the first number'))
# y=int (input('Enter the second number'))

# print(sum(10,10))

def sum(a,b,d=22):
    c = a+b+d
    return c,c/3

x=int (input('Enter the first number'))
y=int (input('Enter the second number'))
# z=int (input('Enter the Third number'))

s = sum(x,y,10)
print(s)

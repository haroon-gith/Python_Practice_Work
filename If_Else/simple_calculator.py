num1 = int(input('Enter the first value 1 :'))
num2 = int(input('Enter the second value 2 :'))
opr = input('Operation that you will apply is... (+,-,*,/)')

if opr == '+':
    print(num1+num2)
elif opr == '-':
    print(num1-num2)
elif opr == '*':
    print(num1*num2)
elif opr == '/':
    print(num1/num2)
else:
    print('Invalid operation....')
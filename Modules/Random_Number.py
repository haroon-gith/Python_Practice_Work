import random
CNumber = random.randint(1,100)
User = int(input('Enter your number---'))
if CNumber>User:
    print('The number is too low try again...')
    print(CNumber)
elif CNumber<User:
    print('The number is too high enter lower one....')
    print(CNumber)
else:
    print('Congratulation the numbers are equal')
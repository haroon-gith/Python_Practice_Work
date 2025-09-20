a = int(input('Enter your total marks:'))
b = int(input('Enter your obtain marks:'))

per = (b/a*100)
if per>=85:
    print('First division A+')
elif per >=65:
    print('Second division B+')
elif per>=40:
    print('Third division C')
else:
    print('Fail')
print(float(per))

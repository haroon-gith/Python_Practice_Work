# This will be perform for stack

# l = []
# while True:
#     i = int(input('''
# 1. Push Element
# 2. Pop Element
# 3.Peek Element
# 4. Display list
# 5. Exit
# '''))
    
#     if i==1:
#         n= input('Enter a value:')
#         l.append(n)
#         print(l)
#     elif i==2:
#         if len(l)==0:
#             print('Empty list')
#         else:
#             p=l.pop()
#             print(p)
#     elif i==3:
#         if len(l)==0:
#             print('Empty list')
#         else:
#             print(f'The last value of a list is {l[-1]}')
#     elif i==4:
#         print(l)
#     elif i==5:
#         break

# This will be perform for Queue

l = []
while True:
    i = int(input('''
1. Push Element
2. Pop first Element
3. Peek first Element
4. Display list
5. Get last Element
6. Exit
Enter your choice: '''))

    if i == 1:
        n = input('Enter a value: ')
        l.append(n)
        print("List:", l)

    elif i == 2:
        if  not l:
            print('Empty list')
        else:
            del l[0]
            print(l)

    elif i == 3:
        if  not l:
            print('Empty list')
        else:
            print(f'The first value in the list is: {l[0]}')

    elif i == 4:
        print("List:", l)

    elif i ==5:
        if not l:
            print('Empty list')
        else:
            print(f'The last element of queue is: {l[-1]}' , l)

    elif i == 6:
        print("Exiting...")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 5.")

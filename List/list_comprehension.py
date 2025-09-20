# to add value in list using append 
l =[]

for a in range(1,51):
    l.append(a)
print(l)

# to use list comprehension method
a = [h for h in range(50,101) if h%2==0]
print(a)

# if you want to convert string into a list then
s = 'Hello'
# l = []
# for a in s:
#     l.append(a)
# print(l)


d = [d for d in s]
print(d)
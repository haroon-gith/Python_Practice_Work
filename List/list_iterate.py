l = [1,4,6,3,'Hello',[10,20,30],'welcome']

le = len(l)
print(le)

# for a in range(0,le-1,1):
#     print(l[a])

# for a in l:
#     print(a)

for a in range(le-1,-1,-1):
    print(l[a],l[5][0::])
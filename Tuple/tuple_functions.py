T = (10,20,30,60,50,40,20,30,10)
print(type(T))

# l= len(T)

# for a in range(l):
#     print(a,T[a])

# for a in T:
#     print(a)

# mi = min(T)
# ma = max(T)
# a = T.count(20)
# print(mi,ma,a)

# a = T.index(20)
# print(a)

indexes = []
for i, val in enumerate(T):
    if val == 20:
        indexes.append(i)

# print(indexes)
# print(T)

s = sum(T)
print(s)

import json
d = '{"Cname":"Python","Fees":1200,"Duration":"2 Months"}'
x = json.loads(d)
print(x)
print(type(x))

for a in x:
    print(a,x[a])
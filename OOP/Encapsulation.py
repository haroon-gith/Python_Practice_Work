class student:
    def __init__(self):
        self.name=""
    def getname(self):
        return self.name
    def setname(self,name):
        self.name = name

S= student()
S.setname("Haroon")
n=S.getname()
print(n)
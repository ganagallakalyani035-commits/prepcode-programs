class Dog:
    count=0
    def __init__(self,name):
        self.name=name
        Dog.count +=1
a=Dog("rex")
b=Dog("fido")
print(a.name,b.name,Dog.count)

















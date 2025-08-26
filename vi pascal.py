class car:
    def __init__(self,color,model,):
        self.color=color
        self.model=model
car1=car("red","bmw")
car2=car("blue","audi")
print(car1.color)
print(car2.model)
        
        
class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

p1=person("john",36)
print(p1.name)
print(p1.age)


class student:
    def __init__(self,name,age,year):
        self.name=name
        self.age=age
        self.year=year
    def welcome(self):
        print("welcome",self.name,"to the class of",self.year)
s1=student("mike",20,2024)
s1.welcome()

class dog:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def bark(self):
        print("woof")
d1=dog("buddy",3)
d1.bark()
print(d1.name)
print(d1.age)





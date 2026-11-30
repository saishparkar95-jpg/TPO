class Person:
    
    def __init__(self,name,age):
        self.name=name
        self.age=age
        
    def getAge(self):
        return self.age

p1 = Person("Saish",20)
p_name = p1.name
p_age = p1.getAge()
print("Name= ",p_name)
print("Age= ",p_age)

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

class circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius
print("Area of circle:", circle(5).area())
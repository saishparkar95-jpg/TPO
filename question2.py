
# 2. Create a class Car . Initialize its attributes - name, brand, color, year 
#       Print all details and if year is less than 2000 print “ {car name } should go in scrap 


class Car:
    def __init__(self,name,brand,color,year):
        self.name=name
        self.brand = brand
        self.color  = color
        self.year = year

    def GetInfo(self):

        print(f'Your name is {self.name} and your car is of brand {self.brand} and its year is {self.year} it is of color {self.color}' )


        if self.year <=2000:
            print("Your Car is nor more under maintainable condition. It needs to go to the ScrapYard")
        else:
            print("Your car is in perfect quality ccondition")


car_1 = Car("Siddharth","Mercedes","Black",2000)
car_1.GetInfo()

car_2 = Car("Max","Corvette","Black",2005)
car_2.GetInfo()
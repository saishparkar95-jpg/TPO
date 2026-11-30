# 1. Create a class named as Dog 
class Dog:
    def __init__(self,name,breed):
        self.name = name
        self.breed = breed

    def GetDogInfo(self):
        print(f'The Dogs name is {self.name} and it is of breed {self.breed}')

# Send its name and breed as parameters to object and print . 
# Create 5 objects of dog class and print values .

dog_1 = Dog("Max","Golden Retriever")
dog_1.GetDogInfo()      

dog_2 = Dog("Lucas","Labrador")
dog_2.GetDogInfo()      


dog_3 = Dog("Dustin","German Shepherd")
dog_3.GetDogInfo()      


dog_4 = Dog("Mike","Pug")
dog_4.GetDogInfo()      


dog_5 = Dog("Steve","Beagle")
dog_5.GetDogInfo()      


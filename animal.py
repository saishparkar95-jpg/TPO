class animal: #parent class
    def __init__(self, name, legs):
        self.name = name
        self.legs = legs

    def display(self): #child class
        print("Animal Name:", self.name)
        print("Number of Legs:", self.legs)
a1 = animal("Dog", 4)
a2 = animal("spider", 8)
a3 = animal("Human", 2)
a4= animal("Snake", 0)

a1.display()
a2.display()
a3.display()
a4.display()
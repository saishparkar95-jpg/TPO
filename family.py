#another example of multiple inheritance
class family:
    def family_info(self):
        print("Inside family class")

class father(family):
    def father_info(self):
        print("Inside father class")

class mother(family):
    def mother_info(self):
        print("Inside mother class")

class son(father, mother):
    def son_info(self):
        print("Inside son class")

s = son()
s.family_info()
s.father_info()
s.mother_info()
s.son_info()
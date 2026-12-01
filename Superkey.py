class Company:
    def get_company_name(self):
        print("In parent class Company")
        return 'Google'
    
class Employee(Company):
    def info(self):
        c_name=super().get_company_name()
        print("Sonal works at",c_name)
        
emp=Employee()
emp.info()
#function add on

class Employee:#build class

    def __init__(self,name,salary,department):
        self.name = name
        self.salary = salary 
        self.department = department

    def ShowData(self):
        print(f"Name : {self.name} salary : {self.salary} working : {self.department}")



#build object
emp1 = Employee("Wish",40000,"Acc")

emp2 = Employee("bank",5000,"CLS")

emp3 = Employee("game",500000,"CEO")

print(emp1.__class__)
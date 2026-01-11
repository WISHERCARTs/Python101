#build constuctor and destuctor
class Employee:#build class

    def __init__(self,name,salary,department):
        self.name = name
        self.salary = salary 
        self.department = department

    def ShowData(self):
        print(f"Name : {self.name} salary : {self.salary} working : {self.department}")



#build object
emp1 = Employee("Wish",40000,"Acc")
emp1.salary = 100000000000000000
emp1.ShowData()
emp2 = Employee("bank",5000,"CLS")
emp2.ShowData()
emp3 = Employee("game",500000,"CEO")
emp3.ShowData()

#ยังไม่มีการห่อหุ้ม ใครจะเข้ามาแก้ก็ได้
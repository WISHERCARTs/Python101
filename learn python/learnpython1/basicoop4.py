'''
ยกตัวอย่างเฉยๆ จิงๆไม่มี() in python
Public
Protected   (_)
Private  (__)
'''
class Employee:#build class

    def __init__(self,name,salary,department):
        #public attribute
        self._name = name
        self._salary = salary 
        self._department = department

    #public medthod
    def _ShowData(self):
        print(f"Name : {self._name} , salary : {self._salary} , working : {self._department}")
        



#build object
emp1 = Employee("Wish",40000,"Acc")
print(emp1._name) #Protected ต้องนิยามการเข้าถึงด้วย
emp1._ShowData()
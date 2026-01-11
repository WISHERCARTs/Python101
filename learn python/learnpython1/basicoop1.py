#name , salary
class Employee:#build class
    #build medthod
    def detail(self,name,salary,department):
        self.name = name  #self.name == attributte
        self.salary = salary 
        self.department = department
        print(f"Name : {self.name} and salary : {self.salary} working : {department}")

#build object
emp1 = Employee()
emp1.detail("Wish",50000,"CEO")

emp2 = Employee()
emp2.detail("NBank",40000,"Gamer")

emp3 = Employee()
emp3.detail("Game",20000,"Cleaner")


# emp1.showData()
# emp2.showData()
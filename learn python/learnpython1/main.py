# File: employee_management.py

data_file = "employee.txt"

class Employee:
    
    def read_employee():
        employees = []
        try:
            with open(data_file, 'r') as file:
                for line in file: #การใช้ลูป for line in file: มีประโยชน์หลัก ๆ ในการอ่านไฟล์ข้อความ (.txt) 
                                    #เพราะไฟล์มักประกอบไปด้วยข้อมูลที่แบ่งเป็นหลายบรรทัด (Lines of text) และแต่ละบรรทัดมีข้อมูลที่แตกต่างกันออกไป
                    name, age, department = line.strip().split(',') #line.strip()อาอักขระช่องว่างและ \n (newline) ที่อาจติดมาจากแต่ละบรรทัดออกไป "John,25,IT\n" → "John,25,IT"
                                                                    #split(',')แยกสตริงตามเครื่องหมาย , ออกเป็น List ##ตัวอย่าง: "John,25,IT" → ['John', '25', 'IT']
                    employees.append({ "name": name,"age": int(age),"department": department #เพิ่มข้อมูลที่ได้จากแต่ละบรรทัดเข้าไปใน employees ซึ่งเป็นลิสต์ของพนักงาน               
                    })
        except FileNotFoundError:
            print(f"Warning: {data_file} not found. A new file will be created.")
        except ValueError as e:
            print(f"Error reading line: {e}")
        return employees  #คืนค่าลิสต์ employees เสมอ

    #ฟังก์ชัน write_employee มีหน้าที่ บันทึกข้อมูลพนักงานกลับไปที่ไฟล์ (employee.txt) 
    #หลังจากที่มีการ เพิ่ม, อัปเดต, หรือ ลบ พนักงานจากลิสต์ (employees) เรียบร้อยแล้ว
    def write_employee(employees):
        with open(data_file, 'w') as file:
            for emp in employees: #วนลูปแต่ละ Dictionary (emp) ในลิสต์ employees แต่ละ emp จะมีข้อมูลเป็น: {"name": "John", "age": 25, "department": "IT"}
                file.write(f"{emp['name']},{emp['age']},{emp['department']}\n")
        print("Data saved successfully!")

    #ฟังก์ชัน employee_record มีหน้าที่ แสดงข้อมูลพนักงานทั้งหมดในลิสต์ employees โดยจะแสดงรายละเอียดของพนักงานแต่ละคนทีละบรรทัด
    def employee_record(employees):
        if not employees:
            print("No employee records found.")
            return
        for emp in employees:
            print(f"Name: {emp['name']}, Age: {emp['age']}, Department: {emp['department']}")


    #ฟังก์ชัน add_employee มีหน้าที่ รับข้อมูลพนักงานใหม่จากผู้ใช้, เพิ่มข้อมูลนั้นลงในลิสต์ employees, 
    #และบันทึกข้อมูลกลับไปยังไฟล์ โดยใช้ Employee.write_employee() เพื่ออัปเดตไฟล์ข้อมูล
    def add_employee(employees):
        name = input("Enter employee name: ")
        age = int(input("Enter employee age: "))
        department = input("Enter employee department: ")
        employees.append({"name": name, "age": age, "department": department})
        Employee.write_employee(employees)
        print("Employee added successfully!")

    #ฟังก์ชัน search_employee มีหน้าที่ ค้นหาพนักงานจากรายชื่อในลิสต์ employees โดยอ้างอิงจากชื่อ (name) และแสดงรายละเอียดหากพบพนักงานที่ตรงกับชื่อที่ค้นหา
    def search_employee(employees):
        search_name = input("Enter the name of the employee to search: ")
        for emp in employees:
            if emp['name'].lower() == search_name.lower():
                print(f"Found: Name: {emp['name']}, Age: {emp['age']}, Department: {emp['department']}")
                return
        print("Employee not found.")

    #ฟังก์ชัน update_employee_detail มีหน้าที่ ค้นหาพนักงานตามชื่อ, แสดงรายละเอียดปัจจุบัน, อัปเดตข้อมูลพนักงานตามอินพุตจากผู้ใช้, และบันทึกข้อมูลกลับไปยังไฟล์
    def update_employee_detail(employees):
        search_name = input("Enter the name of the employee to update: ")
        for emp in employees:
            if emp['name'].lower() == search_name.lower():
                print(f"Current details: Name: {emp['name']}, Age: {emp['age']}, Department: {emp['department']}")
                emp['name'] = input("Enter new name (or press enter to keep current): ") or emp['name']
                emp['age'] = int(input("Enter new age (or press enter to keep current): ") or emp['age'])
                print("Invalid input, age will remain unchanged.")
                emp['department'] = input("Enter new department (or press enter to keep current): ") or emp['department']
                Employee.write_employee(employees)
                print("Employee details updated successfully!")
                return
        print("Employee not found.")

    #ฟังก์ชัน main เป็นจุดเริ่มต้นหลัก (Entry Point) ของโปรแกรมจัดการข้อมูลพนักงาน (Employee Management System) โดยมีหน้าที่:
    def main():
        employees = Employee.read_employee()
        employees = []  # ถ้า employees เป็น None ให้กำหนดเป็นลิสต์ว่าง
        
        while True:
            print("\n===== Employee Management System =====")
            print("1. View all employee records")
            print("2. Add a new employee")
            print("3. Search for an employee by name")
            print("4. Update an employee's details")
            print("5. Exit the program")
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                Employee.employee_record(employees)
            elif choice == "2":
                Employee.add_employee(employees)
            elif choice == "3":
                Employee.search_employee(employees)
            elif choice == "4":
                Employee.update_employee_detail(employees)
            elif choice == "5":
                print("Exiting program. Goodbye!")
                break
            else:
                print("Invalid choice. Please select from 1 to 5.")


# Entry Point
if __name__ == "__main__": #ถูกรันโดยตรง: Employee.main() จะทำงาน
    Employee.main() #ถูก Import เป็นโมดูล: Employee.main() จะไม่ทำงาน
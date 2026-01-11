# class Node:
#     def __init__(self, task_name):
#         self.task_name = task_name
#         self.next = None
#         self.prev = None

# class CircularDoublyLinkedList:
#     def __init__(self):
#         self.head = None
#         self.tail = None

#     def add_first(self, task_name):
#         """ เพิ่มงานใหม่ที่ด้านหน้าของลิสต์ (งานลำดับความสำคัญสูง) """
#         new_node = Node(task_name)
#         if self.head is None:
#             # ถ้าไม่มีงานในลิสต์ ให้สร้างโหนดแรก
#             self.head = self.tail = new_node
#             self.head.next = self.head
#             self.head.prev = self.head
#         else:
#             new_node.next = self.head
#             new_node.prev = self.tail
#             self.tail.next = new_node
#             self.head.prev = new_node
#             self.head = new_node

#     def add_last(self, task_name):
#         """ เพิ่มงานใหม่ที่ท้ายของลิสต์ (งานลำดับความสำคัญต่ำ) """
#         new_node = Node(task_name)
#         if self.head is None:
#             # ถ้าไม่มีงานในลิสต์ ให้สร้างโหนดแรก
#             self.head = self.tail = new_node
#             self.head.next = self.head
#             self.head.prev = self.head
#         else:
#             new_node.prev = self.tail
#             new_node.next = self.head
#             self.tail.next = new_node
#             self.head.prev = new_node
#             self.tail = new_node

#     def remove_task(self, task_name):
#         """ ลบงานที่ทำเสร็จแล้วออกจากลิสต์ """
#         if self.head is None:
#             print("ไม่มีงานให้ลบ")
#             return
        
#         current = self.head
#         while True:
#             if current.task_name == task_name:
#                 if current == self.head:
#                     self.head = self.head.next
#                     self.tail.next = self.head
#                     self.head.prev = self.tail
#                 elif current == self.tail:
#                     self.tail = self.tail.prev
#                     self.tail.next = self.head
#                     self.head.prev = self.tail
#                 else:
#                     current.prev.next = current.next
#                     current.next.prev = current.prev
#                 print(f"งาน '{task_name}' ถูกลบออกแล้ว")
#                 return
            
#             current = current.next
#             if current == self.head:
#                 break
        
#         print(f"ไม่พบงาน '{task_name}'")

#     def traverse_forward(self):
#         """ แสดงลำดับการทำงานของงานจากต้นไปหาท้าย """
#         if self.head is None:
#             print("ไม่มีงานในระบบ")
#             return
        
#         current = self.head
#         while True:
#             print(current.task_name, end=" → ")
#             current = current.next
#             if current == self.head:
#                 break
#         print("(กลับไปจุดเริ่มต้น)")

#     def traverse_backward(self):
#         """ แสดงลำดับการทำงานของงานจากท้ายไปหาต้น """
#         if self.head is None:
#             print("ไม่มีงานในระบบ")
#             return

#         current = self.tail
#         while True:
#             print(current.task_name, end=" ← ")
#             current = current.prev
#             if current == self.tail:
#                 break
#         print("(กลับไปจุดเริ่มต้น)")

# # ทดสอบระบบจัดตารางงานด้วย 5 งาน
# scheduler = CircularDoublyLinkedList()
# scheduler.add_first("งาน 1 - ความสำคัญสูง")
# scheduler.add_last("งาน 2 - ความสำคัญต่ำ")
# scheduler.add_first("งาน 3 - ความสำคัญสูง")
# scheduler.add_last("งาน 4 - ความสำคัญต่ำ")
# scheduler.add_first("งาน 5 - ความสำคัญสูง")

# print("ลำดับการทำงาน (จากต้นไปท้าย):")
# scheduler.traverse_forward()

# print("\nลำดับการทำงาน (จากท้ายไปต้น):")
# scheduler.traverse_backward()

# # ลบงานที่ทำเสร็จแล้ว
# scheduler.remove_task("งาน 3 - ความสำคัญสูง")

# print("\nลำดับการทำงานหลังจากลบงาน:")
# scheduler.traverse_forward()


class Node:
    def __init__(self, data):
        self.data = data  # ใช้ data แทน train_name
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_first(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

    def add_last(self, data):
        new_node = Node(data)
        if self.tail is None:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node

    def remove_node(self, data):
        current = self.head
        while current:
            if current.data == data:
                if current.prev:
                    current.prev.next = current.next
                if current.next:
                    current.next.prev = current.prev
                if current == self.head:
                    self.head = current.next
                if current == self.tail:
                    self.tail = current.prev
                print(f"{data} removed.")
                return
            current = current.next
        print(f"{data} not found.")

    def traverse_forward(self):
        current = self.head
        while current:
            print(current.data, end=" → ")
            current = current.next
        print("NULL")

    def traverse_backward(self):
        current = self.tail
        while current:
            print(current.data, end=" ← ")
            current = current.prev
        print("NULL")

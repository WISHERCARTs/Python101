# คลาสเก็บข้อมูลสินค้า
class Product:
    def __init__(self, sku, name, price, quantity):
        self.sku = sku
        self.name = name
        self.price = price
        self.quantity = quantity

    def __str__(self):
        return f"[{self.sku}] {self.name} - {self.price:.2f} บาท ({self.quantity} ชิ้น)"


# คลาส Hash Table
class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]  # ใช้ separate chaining (list ในแต่ละ bucket)

    def _hash(self, key):
        # แปลง string เป็นเลข ด้วยการรวม ASCII แล้ว mod ด้วยขนาด
        total = 0
        for char in key:
            total += ord(char)
        return total % self.size

    def insert(self, key, value):
        index = self._hash(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                print("❗ SKU นี้มีอยู่แล้วในระบบ")
                return
        self.table[index].append((key, value))
        print("✅ เพิ่มสินค้าเรียบร้อยแล้ว")

    def get(self, key):
        index = self._hash(key)
        for k, v in self.table[index]:
            if k == key:
                return v
        return None

    def update(self, key, new_price=None, new_quantity=None):
        index = self._hash(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                if new_price is not None:
                    v.price = new_price
                if new_quantity is not None:
                    v.quantity = new_quantity
                print("🔄 แก้ไขข้อมูลสำเร็จ")
                return
        print("❌ ไม่พบสินค้านี้")

    def delete(self, key):
        index = self._hash(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                del self.table[index][i]
                print("🗑️ ลบสินค้าสำเร็จ")
                return
        print("❌ ไม่พบสินค้านี้")

    def display(self):
        print("\n=== รายการสินค้าในคลัง ===")
        for bucket in self.table:
            for k, product in bucket:
                print(product)
        print("==========================\n")


# ====================
# ระบบเมนูใช้งาน
# ====================
def menu():
    table = HashTable()

    while True:
        print("=== ระบบจัดการคลังสินค้า ===")
        print("1. เพิ่มสินค้า")
        print("2. ค้นหาสินค้า")
        print("3. แก้ไขสินค้า")
        print("4. ลบสินค้า")
        print("5. แสดงรายการสินค้า")
        print("6. ออกจากระบบ")
        choice = input("เลือกคำสั่ง: ")

        if choice == '1':
            sku = input("รหัสสินค้า: ")
            name = input("ชื่อสินค้า: ")
            price = float(input("ราคา: "))
            quantity = int(input("จำนวน: "))
            p = Product(sku, name, price, quantity)
            table.insert(sku, p)

        elif choice == '2':
            sku = input("ใส่รหัสสินค้า: ")
            product = table.get(sku)
            if product:
                print("🔍 พบสินค้า:", product)
            else:
                print("❌ ไม่พบสินค้านี้")

        elif choice == '3':
            sku = input("ใส่รหัสสินค้า: ")
            price = input("ราคาใหม่ (Enter หากไม่เปลี่ยน): ")
            quantity = input("จำนวนใหม่ (Enter หากไม่เปลี่ยน): ")
            new_price = float(price) if price else None
            new_quantity = int(quantity) if quantity else None
            table.update(sku, new_price, new_quantity)

        elif choice == '4':
            sku = input("ใส่รหัสสินค้า: ")
            table.delete(sku)

        elif choice == '5':
            table.display()

        elif choice == '6':
            print("👋 ออกจากระบบแล้ว")
            break

        else:
            print("❗ คำสั่งไม่ถูกต้อง")


# รันโปรแกรม
if __name__ == "__main__":
    menu()

class Warehouse:
    def __init__(self):
        print("Warehouse created successfully!!!")
        self.serial_numbers = [1001, 1002, 1005, 1001, 1008, 1001]


    def add_stock(self,serial):
        self.serial_numbers.append(serial)
        print(f"product added successfully : {serial}")

    def add_priority_stock(self,serial,priority):
        if int(priority) < len(self.serial_numbers)-1:
            self.serial_numbers.insert(int(priority)-1,serial)
            print(f"product added at priority={priority} and serial number={serial}")
        else:
            print("Enter correct priority")

    def audit_stock(self,serial):
        present=serial in self.serial_numbers
        
        if present:
            count=self.serial_numbers.count(serial)
            index=self.serial_numbers.index(serial)
            print(f"item found its location is {index+1}, and count is {count}")
        else:
            print("Serial number not found")

    def show_all_stock(self):
        print(self.serial_numbers)


    def sell_item(self,serial):
        if serial in self.serial_numbers:
            self.serial_numbers.remove(serial)
            print("item removed successfully")
        else:
            print("Item not found")

    def dispatch_last_item(self):
        item = self.serial_numbers.pop()
        print(f"serial:{item} dispatched successfully!!")

    def remove_by_location(self,location):
        item = self.serial_numbers.pop(int(location)-1)
        print(f"removed item is {item}")

    def clear_damage_batch(self,start,end):
        del self.serial_numbers[int(start):int(end)+1]
        print("Stocke removed successfully")

    
        

        
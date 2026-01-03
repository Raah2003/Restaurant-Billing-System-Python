print("SITA RAM")
from datetime import datetime
class Restaurant:
    def __init__(self, name):
        self.name = name
        self.menu = {
        "Fast_Food": {
        "Burger": 80,
        "Pizza": 150,
        "Pasta": 120,
        "French Fries": 70,
        "Paneer Momos": 130
        },

        "Main_Course": {
        "Paneer Butter Masala": 220,
        "Dal Makhani": 180,
        "Veg Biryani": 200,
        "Butter Roti": 20
       },

       "Hot_Beverages": {
        "Tea": 20,
        "Coffee": 40,
        "Hot Chocolate": 90
       },

       "Cold_Beverages": {
        "Cold Coffee": 80,
        "Lemon Soda": 50,
        "Oreo Shake": 120,
         "Kitkat Shake": 130
       }
     }
        self.total = 0
        self.order_items = []
    # Display the Menu 
    def display_menu(self):
        print("-----------------------------------------------------WELCOME------------------------------------------")
        print(f"--------------------------------------------{self.name} MENU-----------------------------")
        for Categories, Items in self.menu.items():
           print(f"---------{Categories}--------------")
           for item, price in Items.items():
               print(f"{item} : Rs {price}")
   # add item and add price for total
    def add_item(self, item_name, quantity):
        for items in self.menu.values():
            if item_name in items:
                price = items[item_name]   #_get_item_price
                item_total = price*quantity
                self.order_items.append((item_name,quantity,price,item_total)) # save order item
                self.total += item_total
                print(f"{item_name} X {quantity} added Successfully (Rs {item_total})")
                return
        print(f" Now Your Item {item_name} is not Available at yet")
    def show_bill(self, customer_name, mobile, time):
        print("\n-------------BILL-----------------")
        print(f"\nCustomer Name : {customer_name}")
        print(f"\n Contact No. : {mobile}")
        print(f"\nOrder Time : {time}")
        print("-"*30)
        for item, qty, price, item_total in self.order_items:
            print(f"{item} ({qty}X{price} = Rs.{item_total})")
        print("-"*30)
        print(f"Total Ammount : {self.total}")
    def save_order(self, customer_name, mobile, time):
        with open("orders.txt", "a") as file:
            file.write(f"Customer Name : {customer_name}, Mobile No. : {mobile}, Order Time : {order_time}")
            for item, qty, price, item_total in self.order_items:
                file.write(f"\n{item} x {qty} = Rs {item_total}\n")
            file.write(f"Total Bill: Rs {self.total}\n")
            file.write("-" * 40 + "\n")
            file.write("SITA RAM")
        print("Order saved successfully")
    
#Main Proggram...............................................................................
raah = Restaurant("Sita Ram The Royal Restaurant")
print("\nWELCOME TO SITA RAM THE ROYAL RESTAURANT\n")

customer_name = input("Enter Customer Name: ")
mobile= input("Enter Mobile Number: ")
order_time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
raah.display_menu()
item = input("\n Enter Item Name : ")
qty = int(input("Enter Quantity of Item :"))
raah.add_item(item, qty)
while True:
    choice = input("Do u Want Add another item ? YES/NO ").upper()
    if choice == "YES":
       item2 = input("Enter Item Name : ")
       qty2 = int(input("Enter Quantity of Item :"))
       raah.add_item(item2,qty2)
    elif choice == "NO":
        raah.show_bill(customer_name, mobile, order_time)
        print("\nTHANK YOU FOR ORDER 😊 \n 🙏SITA RAM🙏")
        break
    else:
        print("Invalid choice! Enter YES or NO")
    
raah.save_order(customer_name, mobile, order_time)
 

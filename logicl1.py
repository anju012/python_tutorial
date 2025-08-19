class FoodItem:
    def __init__(self, item_id, name, price):
        self.item_id = item_id
        self.name = name
        self.price = price

    def display_info(self):
        print(f"{self.item_id}. {self.name} - Rs {self.price}")



class Order:
    def __init__(self):
        self.cart = {}  

    def add_item(self, food_item, quantity):
        if food_item in self.cart:
            self.cart[food_item] += quantity
        else:
            self.cart[food_item] = quantity
        print(f"{quantity} {food_item.name} added to cart.")

    def remove_item(self, item_id):
        for food_item in list(self.cart.keys()):
            if food_item.item_id == item_id:
                del self.cart[food_item]
                print(f"{food_item.name} removed from cart.")
                return
        print("Item not found in cart.")

    def calculate_total(self):
        total = 0
        for food_item, quantity in self.cart.items():
            total += food_item.price * quantity
        return total

    def display_order(self):
        if not self.cart:
            print("Cart is empty.")
            return
        print("\n--- Your Cart ---")
        for food_item, quantity in self.cart.items():
            print(f"{food_item.name} x {quantity} = Rs {food_item.price * quantity}")
        print(f"Total: Rs {self.calculate_total()}")



def main():

    menu = [
        FoodItem(1, "Pizza", 150),
        FoodItem(2, "Burger", 100),
        FoodItem(3, "Sandwich", 80),
        FoodItem(4, "Fries", 60),
        FoodItem(5, "Coke", 40)
    ]

    order = Order()

    while True:
        print("\n--- Food Menu ---")
        for item in menu:
            item.display_info()

        print("\nOptions:")
        print("1. Show Food Menu")
        print("2. Add Item to Cart")
        print("3. Remove Item from Cart")
        print("4. View Cart")
        print("5. Checkout")

        try:
            choice = int(input("Enter choice: "))
        except ValueError:
            print("Invalid input! Enter a number.")
            continue

        if choice == 1:
            for item in menu:
                item.display_info()

        elif choice == 2:
            try:
                item_id = int(input("Enter Item ID to add: "))
                quantity = int(input("Enter Quantity: "))
                found = False
                for item in menu:
                    if item.item_id == item_id:
                        order.add_item(item, quantity)
                        found = True
                        break
                if not found:
                    print("Invalid Item ID!")
            except ValueError:
                print("Invalid input! Enter numbers only.")

        elif choice == 3:
            try:
                item_id = int(input("Enter Item ID to remove: "))
                order.remove_item(item_id)
            except ValueError:
                print("Invalid input! Enter numbers only.")

        elif choice == 4:
            order.display_order()

        elif choice == 5:
            total = order.calculate_total()
            print(f"\nFinal Bill: Rs {total}")
            print("Thank you for ordering!")
            break

        else:
            print("Invalid choice! Please try again.")



if __name__== "__main__":
      main()



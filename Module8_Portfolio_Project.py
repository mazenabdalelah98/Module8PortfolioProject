# Mazen Abdalelah
# CSC500 - Module 8 Portfolio Project
# Online Shopping Cart
# 01/11/2026

# Step 1: ItemToPurchase class
class ItemToPurchase:
    """
    Represents a single item that can be added to a shopping cart.
    Default values match the assignment requirements.
    """

    def __init__(self, item_name="none", item_price=0, item_quantity=0, item_description="none"):
        self.item_name = item_name              # string
        self.item_price = item_price            # float/int
        self.item_quantity = item_quantity      # int
        self.item_description = item_description  # string

    def print_item_cost(self):
        """
        Prints: ItemName Quantity @ $Price = $Total
        Example: Bottled Water 10 @ $1 = $10
        """
        total_cost = self.item_price * self.item_quantity
        print(f"{self.item_name} {self.item_quantity} @ ${self.item_price} = ${total_cost}")

    def print_item_description(self):
        """
        Prints: ItemName: Description
        """
        print(f"{self.item_name}: {self.item_description}")


# Step 4: ShoppingCart class
class ShoppingCart:
    """
    ShoppingCart holds customer info and a list of ItemToPurchase objects.
    """

    def __init__(self, customer_name="none", current_date="January 1, 2020"):
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items = []  # list of ItemToPurchase objects

    def add_item(self, item_to_purchase):
        """
        Adds an item to the cart_items list.
        """
        self.cart_items.append(item_to_purchase)

    def remove_item(self, item_name):
        """
        Removes an item by name.
        If item not found, prints required message.
        """
        found = False

        for i in range(len(self.cart_items)):
            if self.cart_items[i].item_name == item_name:
                self.cart_items.pop(i)
                found = True
                break

        if not found:
            print("Item not found in cart. Nothing removed.")

    def modify_item(self, item_to_purchase):
        """
        Modifies an item's description, price, and/or quantity if item name is found.
        Only updates fields that are not default values.
        If not found, prints required message.
        """
        found = False

        for cart_item in self.cart_items:
            if cart_item.item_name == item_to_purchase.item_name:
                found = True

                # Update only if not default values
                if item_to_purchase.item_description != "none":
                    cart_item.item_description = item_to_purchase.item_description
                if item_to_purchase.item_price != 0:
                    cart_item.item_price = item_to_purchase.item_price
                if item_to_purchase.item_quantity != 0:
                    cart_item.item_quantity = item_to_purchase.item_quantity

                break

        if not found:
            print("Item not found in cart. Nothing modified.")

    def get_num_items_in_cart(self):
        """
        Returns total quantity of all items in the cart.
        """
        total_quantity = 0
        for item in self.cart_items:
            total_quantity += item.item_quantity
        return total_quantity

    def get_cost_of_cart(self):
        """
        Returns total cost of all items in the cart.
        """
        total_cost = 0
        for item in self.cart_items:
            total_cost += item.item_price * item.item_quantity
        return total_cost

    def print_total(self):
        """
        Outputs the shopping cart total.
        If cart is empty, prints required empty message.
        """
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")

        if len(self.cart_items) == 0:
            print("\nSHOPPING CART IS EMPTY")
            return

        print(f"Number of Items: {self.get_num_items_in_cart()}\n")

        for item in self.cart_items:
            item.print_item_cost()

        print(f"\nTotal: ${self.get_cost_of_cart()}")

    def print_descriptions(self):
        """
        Outputs all item descriptions.
        """
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")
        print("\nItem Descriptions")

        for item in self.cart_items:
            item.print_item_description()


# Step 5: print_menu function
def print_menu(shopping_cart):
    """
    Displays and processes the menu until the user quits.
    """
    choice = ""

    while choice != "q":
        print("\nMENU")
        print("a - Add item to cart")
        print("r - Remove item from cart")
        print("c - Change item quantity")
        print("i - Output items' descriptions")
        print("o - Output shopping cart")
        print("q - Quit")

        choice = input("\nChoose an option:\n").strip().lower()

        # Keep prompting until a valid choice is entered
        while choice not in ["a", "r", "c", "i", "o", "q"]:
            choice = input("Choose an option:\n").strip().lower()

        # Step 8: Add item
        if choice == "a":
            print("\nADD ITEM TO CART")
            name = input("Enter the item name:\n")
            description = input("Enter the item description:\n")
            price = int(input("Enter the item price:\n"))
            quantity = int(input("Enter the item quantity:\n"))

            item = ItemToPurchase(name, price, quantity, description)
            shopping_cart.add_item(item)

        # Step 9: Remove item
        elif choice == "r":
            print("\nREMOVE ITEM FROM CART")
            name = input("Enter name of item to remove:\n")
            shopping_cart.remove_item(name)

        # Step 10: Change item quantity
        elif choice == "c":
            print("\nCHANGE ITEM QUANTITY")
            name = input("Enter the item name:\n")
            quantity = int(input("Enter the new quantity:\n"))

            # Only quantity is changed (other values default so they do not overwrite)
            item = ItemToPurchase(item_name=name, item_quantity=quantity)
            shopping_cart.modify_item(item)

        # Step 6: Output descriptions
        elif choice == "i":
            print("\nOUTPUT ITEMS' DESCRIPTIONS")
            shopping_cart.print_descriptions()

        # Step 6: Output cart
        elif choice == "o":
            print("\nOUTPUT SHOPPING CART")
            shopping_cart.print_total()

        # Quit handled by loop condition


# Steps 7–10: Main program
def main():
    # Step 7: Customer name and date
    customer_name = input("Enter customer's name:\n")
    current_date = input("Enter today's date:\n")

    print(f"\nCustomer name: {customer_name}")
    print(f"Today's date: {current_date}")

    # Create ShoppingCart object
    cart = ShoppingCart(customer_name, current_date)

    # Call menu
    print_menu(cart)


# Run the program
main()

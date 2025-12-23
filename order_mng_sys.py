class User:
    def __init__(self, name, email, number):
        self.name = name
        self.email = email
        self.number = number
        self.orders = []

    def place_an_order(self, order):
        # order should be an Order object
        self.orders.append(order)


class Product:
    def __init__(self, product_name, product_price, quantity_have):
        self.product_name = product_name
        self.product_price = product_price
        self.quantity_have = quantity_have

    def reduce_stock(self, quantity_ordered):
        if quantity_ordered <= self.quantity_have:
            self.quantity_have -= quantity_ordered
        else:
            print(f"Not enough stock for {self.product_name}. Available: {self.quantity_have}")


class Order:
    def __init__(self, user, items):
        """
        user: a User object
        items: a list of tuples -> [(product_object, quantity_ordered), ...]
        """
        self.user = user
        self.items = items  # now includes quantity ordered

    def calculate_total(self):
        total = 0
        for product, quantity_ordered in self.items:
            total += product.product_price * quantity_ordered
        return total

    def reduce_products_stock(self):
        # This is where Order uses its quantity_ordered and calls Product.reduce_stock()
        for product, quantity_ordered in self.items:
            product.reduce_stock(quantity_ordered)

    def show_summary(self):
        print("Order Summary")
        print(f"User name: {self.user.name}")

        for product, quantity_ordered in self.items:
            print(f"{product.product_name} x {quantity_ordered} : {product.product_price}")

        print(f"Total: {self.calculate_total()}")

u1 = User("Ali", "ali@gmail.com", "123")

p1 = Product("Phone", 500, 10)
p2 = Product("Charger", 20, 5)

order1 = Order(u1, [(p1, 2), (p2, 1)])  # <-- quantities stored here
u1.place_an_order(order1)

order1.show_summary()
order1.reduce_products_stock()

print(p1.quantity_have)  # 8
print(p2.quantity_have)  # 4


class Product:

    def __init__(self, name, price, quantity):
        if not name:
            raise Exception("Name cannot be empty")

        if price < 0:
            raise Exception("Price cannot be negative")

        if quantity < 0:
            raise Exception("Quantity cannot be negative")

        self.name = name
        self.price = price
        self.quantity = quantity
        self.active = quantity > 0

    def get_quantity(self):
        return self.quantity

    def set_quantity(self, quantity):

        if quantity < 0:
            raise Exception("Quantity cannot be negative")

        self.quantity = quantity

        if self.quantity == 0:
            self.deactivate()

    def is_active(self):
        return self.active

    def activate(self):
        self.active = True

    def deactivate(self):
        self.active = False

    def show(self):
        print (f"{self.name}, Price: {self.price}, Quantity: {self.quantity}")

    def buy(self, quantity):
        if not self.active:
            raise Exception ("Product is not active")

        if quantity <= 0:
            raise Exception ("Quantity must be greater than 0")

        if quantity > self.quantity:
            raise Exception ("There are not enough products available")

        total_price = self.price * quantity

        # Take the current stock, subtract how many items were bought, and save the new stock.
        self.set_quantity(self.quantity - quantity)

        return total_price




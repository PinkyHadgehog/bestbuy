from products import Product

class Store:

    def __init__(self, product_list):
        self.product_list = product_list


    def add_product(self, product):
        if product not in self.product_list:
            self.product_list.append(product)


    def remove_product(self, product):
        if product in self.product_list:
            self.product_list.remove(product)


    def get_total_quantity(self):
        total_quantity = 0

        for product in self.product_list:
            total_quantity += product.get_quantity()

        return total_quantity

    # Returns all products in the store that are active.
    def get_all_products(self):
        all_products_list = []

        for product in self.product_list:
            if product.is_active():
                all_products_list.append(product)

        return all_products_list

    #Gets a list of tuples, where each tuple has 2 items: Product (Product class) and quantity (int).
    #Buys the products and returns the total price of the order.
    def order(self, shopping_list):
        total_price = 0

        for product, quantity in shopping_list:
            total_price += product.buy(quantity)

        return total_price


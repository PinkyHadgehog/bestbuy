from products import Product
from store import Store

def start(store):
    print("1. List all products in store")
    print("2. Show total amount in store")
    print("3. Make an order")
    print("4. Quit")


def main():
    # setup initial stock of inventory
    # 1. Produkte erstellen
    mac = Product("MacBook Air M2", price=1450, quantity=100)
    bose = Product("Bose QuietComfort Earbuds", price=250, quantity=500)
    pixel = Product("Google Pixel 7", price=500, quantity=250)

    # 2. Initial stock erstellen
    product_list = [mac, bose, pixel]

    # 3. Store erstellen
    best_buy = Store(product_list)

    # 4. Methoden testen
    active_products = best_buy.get_all_products()
    print(active_products)

    print(best_buy.get_total_quantity())

    price = best_buy.order([
        (active_products[0], 1),
        (active_products[1], 2)
    ])

    print(f"Order cost: {price} dollars.")

    start(best_buy)


if __name__ == "__main__":
    main()
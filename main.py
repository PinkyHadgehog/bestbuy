from products import Product
from store import Store


def main():
    # Produkte erstellen
    mac = Product("MacBook Air M2", price=1450, quantity=100)
    bose = Product("Bose QuietComfort Earbuds", price=250, quantity=500)
    pixel = Product("Google Pixel 7", price=500, quantity=250)

    # Store erstellen
    product_list = [mac, bose]
    best_buy = Store(product_list)

    # add_product() testen
    best_buy.add_product(pixel)

    # get_all_products() testen
    active_products = best_buy.get_all_products()
    print(active_products)

    # get_total_quantity() testen
    print(best_buy.get_total_quantity())

    # order() testen
    price = best_buy.order([
        (active_products[0], 1),
        (active_products[1], 2)
    ])

    print(f"Order cost: {price} dollars.")


if __name__ == "__main__":
    main()
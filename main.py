from products import Product
from store import Store

def start(store):
    while True:
        print("-------------------------------------------------------")
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")
        print("-------------------------------------------------------")

        choice = input("Please choose an option: ")

        print(f"You chose option {choice}")

        if choice == "1":
            products = store.get_all_products()

            print("\nAVAILABLE PRODUCTS")
            print("-" * 65)
            print(f"{'No.':<5} {'Product':<30} {'Price':>6} {'Quantity':>10}")

            for index, product in enumerate(products, start=1):
                print(
                    f"{index:<5} "
                    f"{product.name:<30} "
                    f"${product.price:>5} "
                    f"{product.quantity:>10}"
                )

            print("-" * 65)

        elif choice == "2":
            print(store.get_total_quantity())

        elif choice == "3":
            products = store.get_all_products()

            #Go through every product in products, and also keep track of its position.
            for index, product in enumerate(products):
                print(f"{index + 1}. {product.name} - ${product.price} - Quantity: {product.quantity}")

            product_number = int(input("Which product # do you want? "))
            quantity = int(input("What amount do you want? "))

            selected_product = products[product_number - 1]

            shopping_list = [(selected_product, quantity)]

            total_price = store.order(shopping_list)

            print(f"Product added to list! Order cost: {total_price} dollars.")


        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid option")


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
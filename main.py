from products import Product
from store import Store


def start(store: Store) -> None:
    """Run the interactive store menu."""

    while True:
        print("-" * 65)
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")
        print("-" * 65)

        choice = input("Please choose an option: ").strip()

        if choice == "1":
            products = store.get_all_products()

            if not products:
                print("No products available.")
                continue

            print("\nAVAILABLE PRODUCTS")
            print("-" * 65)
            print(
                f"{'No.':<5} "
                f"{'Product':<30} "
                f"{'Price':>10} "
                f"{'Quantity':>10}"
            )

            for index, product in enumerate(products, start=1):
                print(
                    f"{index:<5} "
                    f"{product.name:<30} "
                    f"${product.price:>9.2f} "
                    f"{product.quantity:>10}"
                )

            print("-" * 65)

        elif choice == "2":
            total_quantity = store.get_total_quantity()
            print(f"Total items in store: {total_quantity}")

        elif choice == "3":
            products = store.get_all_products()

            if not products:
                print("No products available.")
                continue

            print("\nAVAILABLE PRODUCTS")

            for index, product in enumerate(products, start=1):
                print(
                    f"{index}. {product.name} - "
                    f"${product.price:.2f} - "
                    f"Quantity: {product.quantity}"
                )

            try:
                product_number = int(
                    input("Which product # do you want? ")
                )

                if not 1 <= product_number <= len(products):
                    print("Invalid product number.")
                    continue

                quantity = int(
                    input("What amount do you want? ")
                )

                if quantity <= 0:
                    print("Quantity must be greater than zero.")
                    continue

                selected_product = products[product_number - 1]

                if quantity > selected_product.quantity:
                    print("There are not enough products available.")
                    continue

                shopping_list = [(selected_product, quantity)]
                total_price = store.order(shopping_list)

                print(
                    f"Order completed successfully! "
                    f"Total cost: ${total_price:.2f}"
                )

            except ValueError as error:
                print(f"Invalid input: {error}")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose between 1 and 4.")


def main() -> None:
    """Initialize the store and start the application."""

    # Initialize products
    mac = Product("MacBook Air M2", price=1450, quantity=100)
    bose = Product("Bose QuietComfort Earbuds", price=250, quantity=500)
    pixel = Product("Google Pixel 7", price=500, quantity=250)

    # Create initial inventory
    product_list = [mac, bose, pixel]

    # Initialize store
    best_buy = Store(product_list)

    # Start interactive menu
    start(best_buy)


if __name__ == "__main__":
    main()
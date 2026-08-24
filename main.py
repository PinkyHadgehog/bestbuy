from products import Product


def main():
    bose = Product("Bose QuietComfort Earbuds", 250, 500)
    mac = Product("MacBook Air M2", 1450, 100)

    bose.show() #checks whether show() works.
    mac.show() #checks whether show() works.

    print(bose.buy(50)) #checks whether the purchase price is calculated correctly and the quantity is reduced.
    print(mac.buy(100)) # buys all MacBooks, so the quantity becomes 0.

    print(mac.is_active())

    bose.set_quantity(1000) #checks if set_quantity() updates the stock correctly.
    bose.show()


if __name__ == "__main__":
    main()
from products import Product


# invalid name
try:
    product = Product("", 500, 10)
except Exception as e:
    print(e)


# negative price
try:
    product = Product("Test", -100, 10)
except Exception as e:
    print(e)


# negative quantity
try:
    product = Product("Test", 100, -5)
except Exception as e:
    print(e)


# product runs out of stock
mac = Product("MacBook Air M2", 1450, 2)

# ordering a quantity too large
mac = Product("MacBook Air M2", 1450, 100)

try:
    mac.buy(200)
except Exception as e:
    print(e)

print(mac.buy(2))
print(mac.get_quantity())
print(mac.is_active())
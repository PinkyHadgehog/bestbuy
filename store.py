from products import Product


class Store:
    """Manage product inventory and process customer orders."""

    def __init__(self, product_list: list[Product]) -> None:
        """Initialize the store with a list of products."""
        self.product_list = product_list.copy()

    def add_product(self, product: Product) -> None:
        """Add a product to the store inventory."""
        if product not in self.product_list:
            self.product_list.append(product)

    def remove_product(self, product: Product) -> None:
        """Remove a product from the store inventory."""
        if product in self.product_list:
            self.product_list.remove(product)

    def get_total_quantity(self) -> int:
        """Return the total quantity of all products."""
        total_quantity = 0

        for product in self.product_list:
            total_quantity += product.get_quantity()

        return total_quantity

    def get_all_products(self) -> list[Product]:
        """Return all active products in the store."""
        all_products_list = []

        for product in self.product_list:
            if product.is_active():
                all_products_list.append(product)

        return all_products_list

    def order(
        self,
        shopping_list: list[tuple[Product, int]]
    ) -> float:
        """Validate and process an order, returning its total price."""

        if not shopping_list:
            raise ValueError("Shopping list cannot be empty")

        requested_quantities = {}

        # Validate and aggregate all requested quantities.
        for product, quantity in shopping_list:

            if product not in self.product_list:
                raise ValueError("Product is not available in this store")

            if not product.is_active():
                raise ValueError("Product is not active")

            if type(quantity) is not int:
                raise ValueError("Quantity must be a whole number")

            if quantity <= 0:
                raise ValueError("Quantity must be greater than zero")

            requested_quantities[product] = (
                requested_quantities.get(product, 0) + quantity
            )

        # Validate the total requested stock for each product.
        for product, quantity in requested_quantities.items():

            if quantity > product.get_quantity():
                raise ValueError(
                    f"Not enough stock available for {product.name}"
                )

        # Process the order only after all validations pass.
        total_price = 0

        for product, quantity in requested_quantities.items():
            total_price += product.buy(quantity)

        return total_price


class Product:
    """Represent a product with pricing and inventory information."""

    def __init__(
        self,
        name: str,
        price: float,
        quantity: int
    ) -> None:
        """Initialize a product and validate its attributes."""

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name cannot be empty")

        if price < 0:
            raise ValueError("Price cannot be negative")

        if type(quantity) is not int:
            raise ValueError("Quantity must be a whole number")

        if quantity < 0:
            raise ValueError("Quantity cannot be negative")

        self.name = name.strip()
        self.price = price
        self.quantity = quantity
        self.active = quantity > 0

    def get_quantity(self) -> int:
        """Return the current product quantity."""
        return self.quantity

    def set_quantity(self, quantity: int) -> None:
        """Update the quantity and product availability."""

        if type(quantity) is not int:
            raise ValueError("Quantity must be a whole number")

        if quantity < 0:
            raise ValueError("Quantity cannot be negative")

        self.quantity = quantity

        if self.quantity == 0:
            self.deactivate()
        else:
            self.activate()

    def is_active(self) -> bool:
        """Return whether the product is active."""
        return self.active

    def activate(self) -> None:
        """Activate the product if stock is available."""
        self.active = self.quantity > 0

    def deactivate(self) -> None:
        """Deactivate the product."""
        self.active = False

    def show(self) -> None:
        """Display product information."""
        print(
            f"{self.name}, "
            f"Price: ${self.price:.2f}, "
            f"Quantity: {self.quantity}"
        )

    def buy(self, quantity: int) -> float:
        """Purchase a product and return the total price."""

        if not self.active:
            raise ValueError("Product is not active")

        if type(quantity) is not int:
            raise ValueError("Quantity must be a whole number")

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        if quantity > self.quantity:
            raise ValueError(
                "There are not enough products available"
            )

        total_price = self.price * quantity

        self.set_quantity(self.quantity - quantity)

        return total_price




import unittest

from products import Product
from store import Store


class TestProduct(unittest.TestCase):
    """Test product initialization, validation and purchase logic."""

    def setUp(self):
        self.mac = Product("MacBook Air M2", 1450, 100)

    def test_product_initialization(self):
        self.assertEqual(self.mac.name, "MacBook Air M2")
        self.assertEqual(self.mac.price, 1450)
        self.assertEqual(self.mac.get_quantity(), 100)
        self.assertTrue(self.mac.is_active())

    def test_empty_product_name(self):
        with self.assertRaises(ValueError):
            Product("", 500, 10)

    def test_whitespace_product_name(self):
        with self.assertRaises(ValueError):
            Product("   ", 500, 10)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            Product("Test", -100, 10)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            Product("Test", 100, -5)

    def test_non_integer_quantity(self):
        with self.assertRaises(ValueError):
            Product("Test", 100, 2.5)

    def test_successful_purchase(self):
        total_price = self.mac.buy(2)

        self.assertEqual(total_price, 2900)
        self.assertEqual(self.mac.get_quantity(), 98)
        self.assertTrue(self.mac.is_active())

    def test_insufficient_stock(self):
        with self.assertRaises(ValueError):
            self.mac.buy(200)

        self.assertEqual(self.mac.get_quantity(), 100)

    def test_zero_purchase_quantity(self):
        with self.assertRaises(ValueError):
            self.mac.buy(0)

    def test_negative_purchase_quantity(self):
        with self.assertRaises(ValueError):
            self.mac.buy(-5)

    def test_non_integer_purchase_quantity(self):
        with self.assertRaises(ValueError):
            self.mac.buy(2.5)

    def test_product_runs_out_of_stock(self):
        self.mac.buy(100)

        self.assertEqual(self.mac.get_quantity(), 0)
        self.assertFalse(self.mac.is_active())

    def test_product_restocking(self):
        self.mac.set_quantity(0)
        self.assertFalse(self.mac.is_active())

        self.mac.set_quantity(50)
        self.assertEqual(self.mac.get_quantity(), 50)
        self.assertTrue(self.mac.is_active())

    def test_inactive_product_purchase(self):
        self.mac.deactivate()

        with self.assertRaises(ValueError):
            self.mac.buy(1)

        self.assertEqual(self.mac.get_quantity(), 100)

    def test_activation_without_stock(self):
        self.mac.set_quantity(0)
        self.mac.activate()

        self.assertFalse(self.mac.is_active())


class TestStore(unittest.TestCase):
    """Test inventory management and order processing."""

    def setUp(self):
        self.mac = Product("MacBook Air M2", 1450, 100)
        self.bose = Product("Bose Earbuds", 250, 500)
        self.pixel = Product("Google Pixel 7", 500, 250)

        self.store = Store([
            self.mac,
            self.bose,
            self.pixel
        ])

    def test_total_quantity(self):
        self.assertEqual(
            self.store.get_total_quantity(), 850
        )

    def test_add_product(self):
        keyboard = Product("Keyboard", 100, 50)
        self.store.add_product(keyboard)

        self.assertIn(
            keyboard, self.store.get_all_products()
        )
        self.assertEqual(
            self.store.get_total_quantity(), 900
        )

    def test_duplicate_product(self):
        self.store.add_product(self.mac)

        self.assertEqual(
            len(self.store.get_all_products()), 3
        )

    def test_remove_product(self):
        self.store.remove_product(self.mac)

        self.assertNotIn(
            self.mac, self.store.get_all_products()
        )
        self.assertEqual(
            self.store.get_total_quantity(), 750
        )

    def test_active_products_only(self):
        self.mac.deactivate()

        self.assertNotIn(
            self.mac, self.store.get_all_products()
        )
        self.assertEqual(
            len(self.store.get_all_products()), 2
        )

    def test_single_product_order(self):
        total_price = self.store.order([
            (self.mac, 2)
        ])

        self.assertEqual(total_price, 2900)
        self.assertEqual(self.mac.get_quantity(), 98)
        self.assertEqual(
            self.store.get_total_quantity(), 848
        )

    def test_multiple_product_order(self):
        total_price = self.store.order([
            (self.mac, 2),
            (self.bose, 3)
        ])

        self.assertEqual(total_price, 3650)
        self.assertEqual(self.mac.get_quantity(), 98)
        self.assertEqual(self.bose.get_quantity(), 497)
        self.assertEqual(
            self.store.get_total_quantity(), 845
        )

    def test_duplicate_order_items(self):
        total_price = self.store.order([
            (self.mac, 2),
            (self.mac, 3)
        ])

        self.assertEqual(total_price, 7250)
        self.assertEqual(self.mac.get_quantity(), 95)

    def test_duplicate_items_exceed_stock(self):
        with self.assertRaises(ValueError):
            self.store.order([
                (self.mac, 60),
                (self.mac, 50)
            ])

        self.assertEqual(self.mac.get_quantity(), 100)

    def test_empty_order(self):
        with self.assertRaises(ValueError):
            self.store.order([])

    def test_product_not_in_store(self):
        keyboard = Product("Keyboard", 100, 50)

        with self.assertRaises(ValueError):
            self.store.order([
                (keyboard, 1)
            ])

        self.assertEqual(keyboard.get_quantity(), 50)

    def test_invalid_order_quantity(self):
        for quantity in [0, -5, 2.5]:
            with self.subTest(quantity=quantity):
                with self.assertRaises(ValueError):
                    self.store.order([
                        (self.mac, quantity)
                    ])

        self.assertEqual(self.mac.get_quantity(), 100)

    def test_inactive_product_order(self):
        self.mac.deactivate()

        with self.assertRaises(ValueError):
            self.store.order([
                (self.mac, 1)
            ])

    def test_failed_order_preserves_inventory(self):
        with self.assertRaises(ValueError):
            self.store.order([
                (self.mac, 2),
                (self.bose, 600)
            ])

        self.assertEqual(self.mac.get_quantity(), 100)
        self.assertEqual(self.bose.get_quantity(), 500)
        self.assertEqual(
            self.store.get_total_quantity(), 850
        )


if __name__ == "__main__":
    unittest.main()
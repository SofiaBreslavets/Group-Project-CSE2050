import unittest

from bst import BSTNode
from customer import Customer
from priority_queue import HeapPriorityQueue, PriorityEntry
from product import Product
from store import Store
from hash_mapping import hash_mapping


class TestBSTNode(unittest.TestCase):
    def test_get_and_missing_key(self):
        with self.assertRaises(KeyError):
            BSTNode(10, "ten").get(20)

        root = BSTNode(50, "middle")
        root = root.put(25, "low")
        root = root.put(75, "high")

        self.assertEqual(root.get(25).value[0], "low")
        with self.assertRaises(KeyError):
            root.get(100)

    def test_floor_and_ceil_boundaries(self):
        root = BSTNode(50, "middle")
        root = root.put(25, "low")
        root = root.put(75, "high")

        self.assertIsNone(root.floor(10))
        self.assertEqual(root.floor(60).key, 50)
        self.assertEqual(root.floor(75).key, 75)
        self.assertIsNone(root.ceil(100))
        self.assertEqual(root.ceil(40).key, 50)
        self.assertEqual(root.ceil(25).key, 25)

    def test_duplicate_price_values_remain_at_one_key(self):
        root = BSTNode(50, [])
        first = Product("P1", "First", 50)
        second = Product("P2", "Second", 50)

        root = root.put(50, first)
        root = root.put(50, second)

        node = root.get(50)
        self.assertEqual(len(node.value), 2)
        self.assertIs(node.value[0], first)
        self.assertIs(node.value[1], second)

    def test_remove_leaf(self):
        root = BSTNode(50, "middle")
        root = root.put(25, "low")
        root = root.put(75, "high")

        root = root.remove(25)

        self.assertIsNone(root.left)
        with self.assertRaises(KeyError):
            root.get(25)

        single = BSTNode(10, "ten")
        self.assertIsNone(single.remove(10))
        with self.assertRaises(KeyError):
            root.remove(500)

    def test_remove_one_and_two_child_nodes(self):
        root = BSTNode(50, "middle")
        root = root.put(25, "low")
        root = root.put(75, "high")
        root = root.put(65, "low-high")
        root = root.put(100, "highest")

        root = root.remove(75)
        self.assertEqual(root.get(65).key, 65)
        self.assertEqual(root.get(100).key, 100)

        root = root.remove(25)
        self.assertIsNotNone(root)
        with self.assertRaises(KeyError):
            root.get(25)

    def test_explicit_left_rotation(self):
        root = BSTNode(10, "ten")
        root.right = BSTNode(20, "twenty")
        root.right.right = BSTNode(30, "thirty")

        rotated = root.rotate_left()

        self.assertEqual(rotated.key, 20)
        self.assertEqual(rotated.left.key, 10)
        self.assertEqual(rotated.right.key, 30)

        insertion_root = BSTNode(10, "ten")
        for key in (20, 30, 40, 50):
            insertion_root = insertion_root.put(key, str(key))

        self.assertIsNotNone(insertion_root.get(10))
        self.assertIsNotNone(insertion_root.get(20))
        self.assertIsNotNone(insertion_root.get(30))
        self.assertIsNotNone(insertion_root.get(40))
        self.assertIsNotNone(insertion_root.get(50))

    def test_explicit_right_rotation(self):
        root = BSTNode(30, "thirty")
        root.left = BSTNode(20, "twenty")
        root.left.left = BSTNode(10, "ten")

        rotated = root.rotate_right()

        self.assertEqual(rotated.key, 20)
        self.assertEqual(rotated.left.key, 10)
        self.assertEqual(rotated.right.key, 30)

        insertion_root = BSTNode(50, "50")
        for key in (40, 30, 20, 10):
            insertion_root = insertion_root.put(key, str(key))

        self.assertIsNotNone(insertion_root.get(10))
        self.assertIsNotNone(insertion_root.get(20))
        self.assertIsNotNone(insertion_root.get(30))
        self.assertIsNotNone(insertion_root.get(40))
        self.assertIsNotNone(insertion_root.get(50))

class TestHeapPriorityQueue(unittest.TestCase):
    def test_empty_queue_find_and_remove_raise(self):
        queue = HeapPriorityQueue()

        self.assertTrue(queue.is_empty())
        self.assertEqual(len(queue), 0)
        with self.assertRaises(IndexError):
            queue.find_min()
        with self.assertRaises(IndexError):
            queue.remove_min()

    def test_priority_entry_accepts_item_and_priority(self):
        entry = PriorityEntry("Order A", 1)

        self.assertEqual(entry.item, "Order A")
        self.assertEqual(entry.priority, 1)

    def test_priority_order_and_empty_after_removal(self):
        queue = HeapPriorityQueue()
        queue.insert("Standard", 3)
        queue.insert("Overnight", 1)
        queue.insert("Expedited", 2)

        self.assertEqual(queue.find_min(), "Overnight")
        self.assertEqual(queue.remove_min(), "Overnight")
        self.assertEqual(queue.remove_min(), "Expedited")
        self.assertEqual(queue.remove_min(), "Standard")
        self.assertTrue(queue.is_empty())

    def test_duplicate_priorities_preserve_insertion_order(self):
        queue = HeapPriorityQueue()
        queue.insert("First", 1)
        queue.insert("Second", 1)
        queue.insert("Third", 1)

        self.assertEqual(queue.remove_min(), "First")
        self.assertEqual(queue.remove_min(), "Second")
        self.assertEqual(queue.remove_min(), "Third")


class TestStoreMilestone5Integration(unittest.TestCase):
    def test_store_price_bst_below_equal_and_above(self):
        store = Store()
        low = Product("P1", "Low", 25)
        middle = Product("P2", "Middle", 50)
        high = Product("P3", "High", 80)
        for product in (middle, low, high):
            self.assertTrue(store.add_product(product))

        self.assertIs(store.find_product_at_or_below_price(60), middle)
        self.assertIs(store.find_product_at_or_below_price(50), middle)
        self.assertIs(store.find_product_at_or_above_price(60), high)
        self.assertIs(store.find_product_at_or_above_price(50), middle)
        self.assertIsNone(store.find_product_at_or_below_price(10))
        self.assertIsNone(store.find_product_at_or_above_price(90))

    def test_store_priority_rejects_unknown_and_invalid_priorities(self):
        store = Store()
        customer = Customer("C1", "Customer")
        product = Product("P1", "Product", 10)
        store.add_customer(customer)
        customer.cart.add_product(product)
        order = store.checkout("C1")

        self.assertFalse(store.add_priority_order("UNKNOWN", 1))
        self.assertFalse(store.add_priority_order(order.get_id(), 0))
        self.assertFalse(store.add_priority_order(order.get_id(), 4))
        self.assertFalse(store.add_priority_order(order.get_id(), "1"))

    def test_store_priority_duplicate_rejected_and_processing_ordered(self):
        store = Store()
        products = [
            Product("P1", "Product 1", 10),
            Product("P2", "Product 2", 20),
            Product("P3", "Product 3", 30),
        ]
        orders = []
        for index, product in enumerate(products, start=1):
            customer = Customer(f"C{index}", f"Customer {index}")
            store.add_customer(customer)
            customer.cart.add_product(product)
            orders.append(store.checkout(customer.get_id()))

        self.assertTrue(store.add_priority_order(orders[0].get_id(), 3))
        self.assertFalse(store.add_priority_order(orders[0].get_id(), 1))
        self.assertTrue(store.add_priority_order(orders[1].get_id(), 1))
        self.assertTrue(store.add_priority_order(orders[2].get_id(), 1))

        self.assertEqual(store.process_priority_order().get_id(), orders[1].get_id())
        self.assertEqual(store.process_priority_order().get_id(), orders[2].get_id())
        self.assertEqual(store.process_priority_order().get_id(), orders[0].get_id())
        self.assertIsNone(store.process_priority_order())

    def test_rush_order_is_removed_from_normal_queue(self):
        store = Store()
        customer1 = Customer("C1", "Rush")
        customer2 = Customer("C2", "Ordinary")
        store.add_customer(customer1)
        store.add_customer(customer2)
        customer1.cart.add_product(Product("P1", "Rush Product", 10))
        customer2.cart.add_product(Product("P2", "Ordinary Product", 20))
        rush = store.checkout("C1")
        ordinary = store.checkout("C2")

        self.assertTrue(store.add_priority_order(rush.get_id(), 1))
        self.assertEqual(store.process_priority_order().get_id(), rush.get_id())
        self.assertEqual(store.process_next_order().get_id(), ordinary.get_id())


if __name__ == "__main__":
    unittest.main()
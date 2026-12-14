from stack import Stack
from order_queue import OrderQueue
from customer import Customer
from product import Product
from order import Order
from hash_mapping import hash_mapping
from bst import BSTNode
from priority_queue import HeapPriorityQueue
from algorithms import (
    bubble_sort,
    selection_sort,
    insertion_sort,
    binary_search,
    recursive_total_price,
    fewest_coins,
    quick_sort,
    merge_sort,
    quick_select
)

class Store:
    """ Initializes a store class with customer, products, orders, and checkout queue """
    def __init__(self):
        self.customers: list[Customer] = []
        self.customer_ids: list[str] = []
        self.products: list[Product] = []
        self.product_ids: list[str] = []
        self.product_map = hash_mapping()
        self.price_bst = None
        self.priority_queue = HeapPriorityQueue()
        self.priority_order_ids = set()
        self.price: list[float] = []
        self.orders: list[Order] = []
        self.order_queue = OrderQueue()
        self.checkout_queue = self.order_queue
        self.processed_stack = Stack()
        self.order_counter: int = 0

    def add_customer(self, customer: Customer):
        """ Adds a customer to the store or returns false if already exists"""
        if customer.customer_id in self.customer_ids: return False
        self.customers.append(customer)
        self.customer_ids.append(customer.customer_id)
        return True

    def add_product(self, product: Product):
        """ Adds a product to the store or returns false if already exists"""
        if product.product_id in self.product_ids: return False
        self.products.append(product)
        self.product_ids.append(product.product_id)
        self.price.append(product.price)
        self.product_map.put(product.product_id, product)
        if self.price_bst is None:
            self.price_bst = BSTNode(product.price, [product])
        else:
            self.price_bst = self.price_bst.put(product.price, product)
        return True 


    def find_customer(self, customer_id: str):
        """ Returns customer object if found, otherwise returns None"""
        return next((c for c in self.customers if c.customer_id == customer_id), None)
    
    def find_product(self, product_id: str):
        """ Returns product object if found, otherwise returns None"""
        try:
            return self.product_map.get(product_id)
        except KeyError:
            return None

    def find_product_at_or_below_price(self, price):
        """Returns the first product at the greatest stored price less or equal than given price, or None"""
        if self.price_bst is None:
            return None
        node = self.price_bst.floor(price)
        return node.value[0] if node is not None else None

    def find_product_at_or_above_price(self, price):
        """Returns the first product at the smallest stored price greater or equal to the given price, or None"""
        if self.price_bst is None:
            return None
        node = self.price_bst.ceil(price)
        return node.value[0] if node is not None else None

    def find_order(self, order_id: str):
        """ Returns order object if found, otherwise returns None"""
        return next((o for o in self.orders if o.get_id() == order_id), None)

    def get_orders(self):
        """ Returns a list of all orders"""
        return self.orders
    
    def checkout(self, customer_id: str):
        """Adds customer's cart to checkout queue, returns the order object if successful"""
        customer = self.find_customer(customer_id)
        if not customer or not hasattr(customer, 'cart') or customer.cart.is_empty():
            return None
        
        self.order_counter += 1
        order = Order(f"ORD-{self.order_counter:03d}", customer, list(customer.cart.get_items()))
        
        self.orders.append(order)
        self.order_queue.enqueue(order) 
        customer.cart.clear()
        return order

    def add_priority_order(self, order_id: str, priority: int):
        """Places an existing order in the priority queue as a rush order.
        Priority: 1 = Overnight, 2 = Expedited, 3 = Standard.
        Returns False for an unknown order, an invalid priority, or an order
        that is already a rush order."""
        if type(priority) is not int or priority not in (1, 2, 3):
            return False
        order = self.find_order(order_id)
        if order is None or order_id in self.priority_order_ids:
            return False
        self.priority_queue.insert(order, priority)
        self.order_queue.remove(order)
        self.priority_order_ids.add(order_id)
        return True

   # def process_priority_order(self):
        """Removes and returns the highest-priority rush order, or None if none waiting"""
        if self.priority_queue.is_empty():
            return None
        order = self.priority_queue.remove_min()
        order.set_status("PROCESSING")
        self.processed_stack.push(order)
        return order #

    def process_priority_order(self):
        if self.priority_queue.is_empty():
            return None
        order = self.priority_queue.remove_min()

    def process_next_order(self):
        """ Processestthe next order in the checkout queue, returns the order"""
        if self.checkout_queue.is_empty(): 
            return None 
        order = self.checkout_queue.dequeue()
        order.set_status("PROCESSING")
        self.processed_stack.push(order)
        return order
    def get_order_history(self):
        """Returns a list of processed orders in order (most recent first)"""
        history = []
        curr = self.processed_stack.linked_list._head
        while curr:
            history.append(curr.item)
            curr = curr.link
        return history

    def bubble_sort_products(self):
        """Sorts products by product ID using bubble sort."""
        bubble_sort(self.products)

    def selection_sort_products(self):
        """Sorts products by product ID using selection sort."""
        selection_sort(self.products)

    def insertion_sort_products(self):
        """Sorts products by product ID using insertion sort."""
        insertion_sort(self.products)

    def binary_search_product(self, product_id: str):
        """Finds and returns a product using binary search."""
        index = binary_search(self.products, product_id)
        return None if index == -1 else self.products[index]

    def recursive_catalog_total(self):
        """Returns the total price of all products recursively."""
        return recursive_total_price(self.products)

    def calculate_change(self, coins: list[int], amount: int):
        """Returns the minimum number of coins needed, or -1 if impossible."""
        return fewest_coins(coins, amount)

    def merge_sort_products(self):
        self.products = merge_sort(self, self.products)

    def quick_sort_products(self):
        self.products = quick_sort(self, self.products)

    def quick_select_product(self, k: int):
        return quick_select(self, self.products, k)

    def quick_select_products(self, k: int):
        return self.quick_select_product(k)

# Backward-compatible lowercase name used by earlier local tests.
store = Store

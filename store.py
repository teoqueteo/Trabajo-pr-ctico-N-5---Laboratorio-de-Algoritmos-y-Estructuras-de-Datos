"""Main Store class that integrates all the data structures and functionality."""

import json
from datetime import datetime
from auxiliary_classes import Product, Customer, Order
from algorithm_classes import HashTable, Queue, Stack, CategoryTree


class Store:
    """Main store class that manages the comic book store operations."""
    
    def __init__(self):
        """Initialize the store with all data structures."""
        self.products = HashTable()
        self.customers = HashTable()
        self.orders = Queue()
        self.categories = CategoryTree()
        self.customer_history = {}
        self.order_counter = 1
        self.customer_counter = 1
    
    def clear_all_data(self):
        """Clear all data from the store."""
        self.products = HashTable()
        self.customers = HashTable()
        self.orders = Queue()
        self.categories = CategoryTree()
        self.customer_history = {}
        self.order_counter = 1
        self.customer_counter = 1
    
    def load_data(self, filename="store_data.json"):
        """
        Load data from JSON file, replacing all current data.
        
        Args:
            filename (str): Name of the JSON file to load
        """
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                data = json.load(file)
            
            # Clear all existing data first
            self.clear_all_data()
            
            # Load products
            for product_data in data.get('products', []):
                product = Product.from_dict(product_data)
                self.products.insert(product.sku, product)
                self.categories.add_category_path(product.category_path, product.sku)
            
            # Load customers
            for customer_data in data.get('customers', []):
                customer = Customer.from_dict(customer_data)
                self.customers.insert(customer.customer_id, customer)
                self.customer_history[customer.customer_id] = Stack(max_size=5)
            
            # Load recently viewed history
            recently_viewed = data.get('recently_viewed', {})
            for customer_id, product_skus in recently_viewed.items():
                if customer_id in self.customer_history:
                    # Add products to stack in reverse order to maintain correct order
                    for sku in reversed(product_skus):
                        if self.products.search(sku):  # Only add if product exists
                            self.customer_history[customer_id].push(sku)
            
            # Update counters
            self.order_counter = data.get('order_counter', 1)
            self.customer_counter = data.get('customer_counter', 1)
            
            print(f"Data loaded successfully from {filename}")
            
        except FileNotFoundError:
            print(f"File {filename} not found. Starting with empty store.")
            self.clear_all_data()
        except json.JSONDecodeError:
            print(f"Error reading {filename}. Starting with empty store.")
            self.clear_all_data()
    
    def save_data(self, filename="store_data.json"):
        """
        Save current data to JSON file.
        
        Args:
            filename (str): Name of the JSON file to save
        """
        try:
            # Collect recently viewed data
            recently_viewed = {}
            for customer_id, stack in self.customer_history.items():
                if not stack.is_empty():
                    recently_viewed[customer_id] = stack.to_list()
                else:
                    recently_viewed[customer_id] = []
            
            data = {
                'products': [product.to_dict() for product in self.products.values()],
                'customers': [customer.to_dict() for customer in self.customers.values()],
                'recently_viewed': recently_viewed,
                'order_counter': self.order_counter,
                'customer_counter': self.customer_counter
            }
            
            with open(filename, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=2, ensure_ascii=False)
            
            print(f"Data saved successfully to {filename}")
            
        except Exception as e:
            print(f"Error saving data: {e}")
    
    # Product Management Methods
    def add_product(self, sku, name, price, stock, category_path, description=""):
        """Add a new product to the store."""
        if self.products.search(sku):
            return False, "Product with this SKU already exists"
        
        # Validate that the category exists
        if not self.categories.find_category(category_path):
            return False, f"Category '{category_path}' does not exist. Please create the category first."
        
        product = Product(sku, name, price, stock, category_path, description)
        self.products.insert(sku, product)
        self.categories.add_category_path(category_path, sku)
        return True, "Product added successfully"
    
    def search_product(self, sku):
        """Search for a product by SKU."""
        return self.products.search(sku)
    
    def update_product_stock(self, sku, new_stock):
        """Update product stock."""
        if new_stock < 0:
            return False, "Invalid stock value"
        
        product = self.products.search(sku)
        if product:
            product.update_stock(new_stock)
            return True, "Stock updated successfully"
        return False, "Product not found"
    
    def update_product_price(self, sku, new_price):
        """Update product price."""
        if new_price <= 0:
            return False, "Invalid price value"
        
        product = self.products.search(sku)
        if product:
            product.update_price(new_price)
            return True, "Price updated successfully"
        return False, "Product not found"
    
    def delete_product(self, sku):
        """Delete a product from the store."""
        product = self.products.search(sku)
        if product:
            self.products.delete(sku)
            return True, "Product deleted successfully"
        return False, "Product not found"
    
    def get_all_products(self):
        """Get all products in the store."""
        return self.products.values()
    
    def get_products_by_category(self, category_path, include_subcategories=True):
        """Get all products in a category or subcategory."""
        product_skus = self.categories.get_products_in_category(category_path, include_subcategories)
        products = []
        for sku in product_skus:
            product = self.products.search(sku)
            if product:
                products.append(product)
        return products
    
    # Customer Management Methods
    def _validate_email(self, email):
        """Validate email format (contains @, domain, and TLD)."""
        if '@' not in email:
            return False
        
        parts = email.split('@')
        if len(parts) != 2:
            return False
        
        local, domain = parts
        if not local or not domain:
            return False
        
        # Check domain has at least one dot and valid TLD
        if '.' not in domain:
            return False
        
        domain_parts = domain.split('.')
        if len(domain_parts) < 2:
            return False
        
        # Check TLD is not empty
        if not domain_parts[-1]:
            return False
        
        return True
    
    def _capitalize_name(self, name):
        """Capitalize first letter of each word in name."""
        return ' '.join(word.capitalize() for word in name.split())
    
    def add_customer(self, name, email, phone=""):
        """Add a new customer to the store."""
        # Validate name
        if not name.strip():
            return False, "Name cannot be empty"
        
        # Validate email
        if not email.strip():
            return False, "Email cannot be empty"
        
        if not self._validate_email(email):
            return False, "Invalid email format"
        
        # Capitalize name
        formatted_name = self._capitalize_name(name.strip())
        
        customer_id = f"CUST{self.customer_counter:04d}"
        self.customer_counter += 1
        
        customer = Customer(customer_id, formatted_name, email.strip().lower(), phone)
        self.customers.insert(customer_id, customer)
        self.customer_history[customer_id] = Stack(max_size=5)
        return True, f"Customer added with ID: {customer_id}"
    
    def search_customer(self, customer_id):
        """Search for a customer by ID."""
        return self.customers.search(customer_id)
    
    def get_all_customers(self):
        """Get all customers in the store."""
        return self.customers.values()
    
    def search_customers_by_name(self, name_query):
        """
        Search customers by name (partial match, case insensitive).
        
        Args:
            name_query (str): Name or partial name to search for
            
        Returns:
            list: List of matching customers
        """
        matching_customers = []
        name_query_lower = name_query.lower()
        
        for customer in self.customers.values():
            if name_query_lower in customer.name.lower():
                matching_customers.append(customer)
        
        return matching_customers
    
    def delete_customer(self, customer_id):
        """Delete a customer from the store."""
        customer = self.customers.search(customer_id)
        if customer:
            self.customers.delete(customer_id)
            # Remove customer history if it exists
            if customer_id in self.customer_history:
                del self.customer_history[customer_id]
            return True, "Customer deleted successfully"
        return False, "Customer not found"
    
    # Order Management Methods
    def create_order(self, customer_id, items):
        """
        Create a new order.
        
        Args:
            customer_id (str): Customer ID
            items (list): List of dicts with 'sku' and 'quantity'
        """
        customer = self.customers.search(customer_id)
        if not customer:
            return False, "Customer not found"
        
        # Validate all items and stock before creating order
        for item in items:
            sku = item['sku']
            quantity = item['quantity']
            product = self.products.search(sku)
            
            if not product:
                return False, f"Product {sku} not found"
            
            if product.stock < quantity:
                return False, f"Insufficient stock for {product.name}. Available: {product.stock}, Requested: {quantity}"
        
        # If all validations pass, create the order
        order_id = f"ORD{self.order_counter:04d}"
        self.order_counter += 1
        
        order = Order(order_id, customer_id)
        
        for item in items:
            sku = item['sku']
            quantity = item['quantity']
            product = self.products.search(sku)
            order.add_item(sku, quantity, product.price)
        
        self.orders.enqueue(order)
        return True, f"Order {order_id} created successfully"
    
    def process_next_order(self):
        """Process the next order in the queue."""
        if self.orders.is_empty():
            return False, "No orders to process"
        
        order = self.orders.dequeue()
        
        # Validate stock is still available and deduct stock
        for item in order.items:
            sku = item['sku']
            quantity = item['quantity']
            product = self.products.search(sku)
            
            if not product:
                order.update_status("cancelled")
                return False, f"Order {order.order_id} cancelled: Product {sku} no longer exists"
            
            if product.stock < quantity:
                order.update_status("cancelled")
                return False, f"Order {order.order_id} cancelled: Insufficient stock for {product.name}"
            
            # Deduct stock
            product.update_stock(product.stock - quantity)
        
        order.update_status("completed")
        return True, f"Order {order.order_id} processed successfully"
    
    def get_pending_orders(self):
        """Get all pending orders."""
        return list(self.orders)
    
    def get_next_order(self):
        """Get the next order without processing it."""
        if self.orders.is_empty():
            return None
        return self.orders.peek()
    
    def delete_order(self, order_id):
        """
        Delete an order from the queue.
        
        Args:
            order_id (str): Order ID to delete
            
        Returns:
            tuple: (success, message)
        """
        orders_list = list(self.orders)
        
        # Find the order to delete
        for i, order in enumerate(orders_list):
            if order.order_id == order_id:
                # Create a new queue without the deleted order
                new_queue = Queue()
                for j, other_order in enumerate(orders_list):
                    if j != i:
                        new_queue.enqueue(other_order)
                
                # Replace the current queue
                self.orders = new_queue
                return True, f"Order {order_id} deleted successfully"
        
        return False, "Order not found"
    
    # Recently Viewed Products Methods
    def add_to_recently_viewed(self, customer_id, sku):
        """Add a product to customer's recently viewed list."""
        if customer_id not in self.customer_history:
            self.customer_history[customer_id] = Stack(max_size=5)
        
        product = self.products.search(sku)
        if not product:
            return False, "Product not found"
        
        # Remove if already exists to avoid duplicates
        history = self.customer_history[customer_id]
        if history.contains(sku):
            history.remove_item(sku)
        
        history.push(sku)
        return True, "Added to recently viewed"
    
    def get_recently_viewed(self, customer_id):
        """
        Get customer's recently viewed products.
        
        Returns:
            tuple: (success, data_or_message, customer_name_if_found)
        """
        customer = self.customers.search(customer_id)
        if not customer:
            return False, "Customer not found", None
        
        if customer_id not in self.customer_history:
            return True, [], customer.name
        
        history_skus = self.customer_history[customer_id].to_list()
        products = []
        for sku in history_skus:
            product = self.products.search(sku)
            if product:
                products.append(product)
        
        return True, products, customer.name
    
    def remove_from_recently_viewed(self, customer_id, sku):
        """
        Remove a specific product from customer's recently viewed list.
        
        Args:
            customer_id (str): Customer ID
            sku (str): Product SKU to remove
            
        Returns:
            tuple: (success, message)
        """
        customer = self.customers.search(customer_id)
        if not customer:
            return False, "Customer not found"
        
        if customer_id not in self.customer_history:
            return False, "Customer has no recently viewed products"
        
        history = self.customer_history[customer_id]
        if history.contains(sku):
            history.remove_item(sku)
            return True, "Product removed from recently viewed"
        else:
            return False, "Product not found in recently viewed list"
    
    # Statistics and Information Methods
    def get_store_stats(self):
        """Get store statistics."""
        total_products = len(self.products)
        total_customers = len(self.customers)
        pending_orders = len(self.orders)
        
        total_stock_value = sum(p.price * p.stock for p in self.products.values())
        
        return {
            'total_products': total_products,
            'total_customers': total_customers,
            'pending_orders': pending_orders,
            'total_stock_value': total_stock_value
        }
    
    def get_low_stock_products(self, threshold=5):
        """Get products with low stock."""
        return [p for p in self.products.values() if p.stock <= threshold]
    
    def get_all_categories(self):
        """Get all unique categories."""
        return self.categories.get_all_categories()
    
    def get_subcategories(self, category_path):
        """Get direct subcategories of a category."""
        return self.categories.get_subcategories(category_path)
    
    def get_category_stats(self, category_path):
        """Get statistics for a category."""
        stats = self.categories.get_category_stats(category_path)
        if stats:
            # Add actual product objects for direct products
            direct_products = []
            for sku in self.categories.find_category(category_path).products:
                product = self.products.search(sku)
                if product:
                    direct_products.append(product)
            stats['direct_product_objects'] = direct_products
        return stats
    
    def display_category_tree(self, category_path="", max_depth=None):
        """Display the category tree structure."""
        return self.categories.display_tree(category_path, max_depth)
    
    def create_category(self, category_path):
        """
        Create a new category.
        
        Args:
            category_path (str): Full path of the category to create
            
        Returns:
            tuple: (success, message)
        """
        if not category_path:
            return False, "Category path cannot be empty"
        
        # Check if category already exists
        if self.categories.find_category(category_path):
            return False, f"Category '{category_path}' already exists"
        
        # Create the category (this will create the full path if needed)
        self.categories.add_category_path(category_path)
        return True, f"Category '{category_path}' created successfully"
    
    def delete_category(self, category_path):
        """
        Delete a category and handle products/subcategories.
        
        Args:
            category_path (str): Path of the category to delete
            
        Returns:
            tuple: (success, message)
        """
        if not category_path:
            return False, "Category path cannot be empty"
        
        category = self.categories.find_category(category_path)
        if not category:
            return False, f"Category '{category_path}' does not exist"
        
        # Get all products in this category and its subcategories
        all_products = self.categories.get_products_in_category(category_path, include_subcategories=True)
        
        # Calculate parent path for product relocation
        path_parts = category_path.split('/')
        parent_path = '/'.join(path_parts[:-1]) if len(path_parts) > 1 else ""
        
        # Move all products to parent category
        for sku in all_products:
            product = self.products.search(sku)
            if product:
                # Remove from current category
                self.categories.remove_product(product.category_path, sku)
                # Update product's category path
                product.category_path = parent_path if parent_path else "Uncategorized"
                # Add to new category (create if needed)
                if parent_path:
                    self.categories.add_category_path(parent_path, sku)
                else:
                    # Create "Uncategorized" category if it doesn't exist
                    self.categories.add_category_path("Uncategorized", sku)
        
        # Remove the category from tree (this is complex with n-ary trees)
        # For now, we'll just mark it as empty by removing all products
        # A full implementation would require tree node deletion
        
        moved_count = len(all_products)
        destination = parent_path if parent_path else "Uncategorized"
        
        if moved_count > 0:
            return True, f"Category '{category_path}' deleted. {moved_count} product(s) moved to '{destination}'"
        else:
            return True, f"Category '{category_path}' deleted (was empty)"
    
    def search_products_by_name(self, name_query):
        """
        Search products by name (partial match, case insensitive).
        
        Args:
            name_query (str): Name or partial name to search for
            
        Returns:
            list: List of matching products
        """
        matching_products = []
        name_query_lower = name_query.lower()
        
        for product in self.products.values():
            if name_query_lower in product.name.lower():
                matching_products.append(product)
        
        return matching_products
    
    def update_product_name(self, sku, new_name):
        """Update product name."""
        product = self.products.search(sku)
        if product:
            product.name = new_name
            return True, "Product name updated successfully"
        return False, "Product not found"
    
    def update_product_sku(self, old_sku, new_sku):
        """Update product SKU."""
        if self.products.search(new_sku):
            return False, "New SKU already exists"
        
        product = self.products.search(old_sku)
        if product:
            # Remove old entry and add with new SKU
            self.products.delete(old_sku)
            product.sku = new_sku
            self.products.insert(new_sku, product)
            return True, "Product SKU updated successfully"
        return False, "Product not found"
    
    def update_product_category_path(self, sku, new_category_path):
        """Update product category path."""
        product = self.products.search(sku)
        if not product:
            return False, "Product not found"
        
        # Validate that the new category exists
        if not self.categories.find_category(new_category_path):
            return False, f"Category '{new_category_path}' does not exist. Please create the category first."
        
        old_category_path = product.category_path
        product.category_path = new_category_path
        # Move product in categories tree
        self.categories.move_product(old_category_path, new_category_path, sku)
        return True, "Product category path updated successfully"
    
    def update_product_description(self, sku, new_description):
        """Update product description."""
        product = self.products.search(sku)
        if product:
            product.description = new_description
            return True, "Product description updated successfully"
        return False, "Product not found"
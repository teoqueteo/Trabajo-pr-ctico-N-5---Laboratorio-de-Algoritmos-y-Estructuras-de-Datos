"""Order class for the comic book store system."""

from datetime import datetime


class Order:
    """Represents an order in the comic book store."""
    
    def __init__(self, order_id, customer_id, items=None, status="pending"):
        """
        Initialize an Order instance.
        
        Args:
            order_id (str): Unique order identifier
            customer_id (str): Customer who placed the order
            items (list): List of order items (dicts with 'sku' and 'quantity')
            status (str): Order status ('pending', 'processing', 'completed', 'cancelled')
        """
        self.order_id = order_id
        self.customer_id = customer_id
        self.items = items if items is not None else []
        self.status = status
        self.created_at = datetime.now()
        self.total_amount = 0.0
    
    def add_item(self, sku, quantity, price):
        """
        Add an item to the order.
        
        Args:
            sku (str): Product SKU
            quantity (int): Quantity of the product
            price (float): Price per unit
        """
        item = {
            'sku': sku,
            'quantity': quantity,
            'price': price,
            'subtotal': quantity * price
        }
        self.items.append(item)
        self.calculate_total()
    
    def remove_item(self, sku):
        """
        Remove an item from the order.
        
        Args:
            sku (str): Product SKU to remove
            
        Returns:
            bool: True if item was removed, False if not found
        """
        for i, item in enumerate(self.items):
            if item['sku'] == sku:
                self.items.pop(i)
                self.calculate_total()
                return True
        return False
    
    def calculate_total(self):
        """Calculate the total amount of the order."""
        self.total_amount = sum(item['subtotal'] for item in self.items)
    
    def update_status(self, status):
        """
        Update order status.
        
        Args:
            status (str): New status
        """
        valid_statuses = ["pending", "processing", "completed", "cancelled"]
        if status in valid_statuses:
            self.status = status
        else:
            raise ValueError(f"Invalid status. Must be one of: {valid_statuses}")
    
    def get_item_count(self):
        """
        Get total number of items in the order.
        
        Returns:
            int: Total quantity of all items
        """
        return sum(item['quantity'] for item in self.items)
    
    def __str__(self):
        """String representation of the order."""
        return (f"Order {self.order_id} - Customer: {self.customer_id} - "
                f"Status: {self.status} - Total: ${self.total_amount:.2f}")
    
    def __repr__(self):
        """Detailed string representation of the order."""
        return (f"Order(order_id='{self.order_id}', customer_id='{self.customer_id}', "
                f"status='{self.status}', total_amount={self.total_amount})")
    
    def to_dict(self):
        """
        Convert order to dictionary format.
        
        Returns:
            dict: Order data as dictionary
        """
        return {
            'order_id': self.order_id,
            'customer_id': self.customer_id,
            'items': self.items,
            'status': self.status,
            'created_at': self.created_at.isoformat(),
            'total_amount': self.total_amount
        }
    
    @classmethod
    def from_dict(cls, data):
        """
        Create Order instance from dictionary.
        
        Args:
            data (dict): Order data dictionary
            
        Returns:
            Order: New Order instance
        """
        order = cls(
            order_id=data['order_id'],
            customer_id=data['customer_id'],
            items=data.get('items', []),
            status=data.get('status', 'pending')
        )
        if 'created_at' in data:
            order.created_at = datetime.fromisoformat(data['created_at'])
        if 'total_amount' in data:
            order.total_amount = data['total_amount']
        else:
            order.calculate_total()
        return order
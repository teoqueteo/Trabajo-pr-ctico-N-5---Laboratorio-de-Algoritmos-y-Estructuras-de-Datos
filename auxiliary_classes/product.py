"""Product class for the comic book store system."""


class Product:
    """Represents a product in the comic book store."""
    
    def __init__(self, sku, name, price, stock, category_path, description=""):
        """
        Initialize a Product instance.
        
        Args:
            sku (str): Unique product identifier
            name (str): Product name
            price (float): Product price
            stock (int): Available stock quantity
            category_path (str): Category hierarchy path (e.g., "Comics/DC/Batman")
            description (str): Product description
        """
        self.sku = sku
        self.name = name
        self.price = price
        self.stock = stock
        self.category_path = category_path
        self.description = description
    
    def update_stock(self, quantity):
        """
        Update product stock.
        
        Args:
            quantity (int): New stock quantity
        """
        self.stock = quantity
    
    def update_price(self, price):
        """
        Update product price.
        
        Args:
            price (float): New price
        """
        self.price = price
    
    def is_available(self):
        """
        Check if product is available (stock > 0).
        
        Returns:
            bool: True if product is available
        """
        return self.stock > 0
    
    def __str__(self):
        """String representation of the product."""
        return f"{self.name} (SKU: {self.sku}) - ${self.price} - Stock: {self.stock}"
    
    def __repr__(self):
        """Detailed string representation of the product."""
        return (f"Product(sku='{self.sku}', name='{self.name}', "
                f"price={self.price}, stock={self.stock}, "
                f"category_path='{self.category_path}')")
    
    def to_dict(self):
        """
        Convert product to dictionary format.
        
        Returns:
            dict: Product data as dictionary
        """
        return {
            'sku': self.sku,
            'name': self.name,
            'price': self.price,
            'stock': self.stock,
            'category_path': self.category_path,
            'description': self.description
        }
    
    @classmethod
    def from_dict(cls, data):
        """
        Create Product instance from dictionary.
        
        Args:
            data (dict): Product data dictionary
            
        Returns:
            Product: New Product instance
        """
        return cls(
            sku=data['sku'],
            name=data['name'],
            price=data['price'],
            stock=data['stock'],
            category_path=data['category_path'],
            description=data.get('description', '')
        )
"""Customer class for the comic book store system."""


class Customer:
    """Represents a customer in the comic book store."""
    
    def __init__(self, customer_id, name, email, phone=""):
        """
        Initialize a Customer instance.
        
        Args:
            customer_id (str): Unique customer identifier
            name (str): Customer name
            email (str): Customer email
            phone (str): Customer phone number
        """
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.phone = phone
    
    def update_contact_info(self, email=None, phone=None):
        """
        Update customer contact information.
        
        Args:
            email (str, optional): New email address
            phone (str, optional): New phone number
        """
        if email:
            self.email = email
        if phone:
            self.phone = phone
    
    def __str__(self):
        """String representation of the customer."""
        return f"{self.name} (ID: {self.customer_id}) - {self.email}"
    
    def __repr__(self):
        """Detailed string representation of the customer."""
        return (f"Customer(customer_id='{self.customer_id}', name='{self.name}', "
                f"email='{self.email}', phone='{self.phone}')")
    
    def to_dict(self):
        """
        Convert customer to dictionary format.
        
        Returns:
            dict: Customer data as dictionary
        """
        return {
            'customer_id': self.customer_id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone
        }
    
    @classmethod
    def from_dict(cls, data):
        """
        Create Customer instance from dictionary.
        
        Args:
            data (dict): Customer data dictionary
            
        Returns:
            Customer: New Customer instance
        """
        return cls(
            customer_id=data['customer_id'],
            name=data['name'],
            email=data['email'],
            phone=data.get('phone', '')
        )
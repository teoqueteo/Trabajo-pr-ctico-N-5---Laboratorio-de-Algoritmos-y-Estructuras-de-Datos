"""Hash table implementation with linear probing for collision resolution."""


class HashTable:
    """Hash table implementation with linear probing for product management."""
    
    def __init__(self, initial_size=16):
        """
        Initialize hash table.
        
        Args:
            initial_size (int): Initial size of the hash table
        """
        self.size = initial_size
        self.count = 0
        self.table = [None] * self.size
        self.deleted = [False] * self.size
    
    def _hash(self, key):
        """
        Hash function using string hash.
        
        Args:
            key (str): Key to hash
            
        Returns:
            int: Hash value
        """
        hash_value = 0
        for char in str(key):
            hash_value = (hash_value * 31 + ord(char)) % self.size
        return hash_value
    
    def _resize(self):
        """Resize the hash table when load factor exceeds 0.7."""
        old_table = self.table
        old_deleted = self.deleted
        old_size = self.size
        
        self.size = old_size * 2
        self.count = 0
        self.table = [None] * self.size
        self.deleted = [False] * self.size
        
        for i in range(old_size):
            if old_table[i] is not None and not old_deleted[i]:
                key, value = old_table[i]
                self.insert(key, value)
    
    def insert(self, key, value):
        """
        Insert a key-value pair into the hash table.
        
        Args:
            key (str): Key to insert
            value: Value to insert
        """
        if self.count >= self.size * 0.7:
            self._resize()
        
        index = self._hash(key)
        original_index = index
        
        while True:
            if self.table[index] is None or self.deleted[index]:
                self.table[index] = (key, value)
                self.deleted[index] = False
                self.count += 1
                return
            elif self.table[index][0] == key:
                self.table[index] = (key, value)
                return
            
            index = (index + 1) % self.size
            if index == original_index:
                raise Exception("Hash table is full")
    
    def search(self, key):
        """
        Search for a value by key.
        
        Args:
            key (str): Key to search for
            
        Returns:
            Value if found, None otherwise
        """
        index = self._hash(key)
        original_index = index
        
        while self.table[index] is not None:
            if not self.deleted[index] and self.table[index][0] == key:
                return self.table[index][1]
            
            index = (index + 1) % self.size
            if index == original_index:
                break
        
        return None
    
    def delete(self, key):
        """
        Delete a key-value pair from the hash table.
        
        Args:
            key (str): Key to delete
            
        Returns:
            bool: True if deleted, False if not found
        """
        index = self._hash(key)
        original_index = index
        
        while self.table[index] is not None:
            if not self.deleted[index] and self.table[index][0] == key:
                self.deleted[index] = True
                self.count -= 1
                return True
            
            index = (index + 1) % self.size
            if index == original_index:
                break
        
        return False
    
    def update(self, key, value):
        """
        Update a value for an existing key.
        
        Args:
            key (str): Key to update
            value: New value
            
        Returns:
            bool: True if updated, False if key not found
        """
        index = self._hash(key)
        original_index = index
        
        while self.table[index] is not None:
            if not self.deleted[index] and self.table[index][0] == key:
                self.table[index] = (key, value)
                return True
            
            index = (index + 1) % self.size
            if index == original_index:
                break
        
        return False
    
    def keys(self):
        """
        Get all keys in the hash table.
        
        Returns:
            list: List of all keys
        """
        return [self.table[i][0] for i in range(self.size) 
                if self.table[i] is not None and not self.deleted[i]]
    
    def values(self):
        """
        Get all values in the hash table.
        
        Returns:
            list: List of all values
        """
        return [self.table[i][1] for i in range(self.size) 
                if self.table[i] is not None and not self.deleted[i]]
    
    def items(self):
        """
        Get all key-value pairs in the hash table.
        
        Returns:
            list: List of (key, value) tuples
        """
        return [self.table[i] for i in range(self.size) 
                if self.table[i] is not None and not self.deleted[i]]
    
    def is_empty(self):
        """
        Check if hash table is empty.
        
        Returns:
            bool: True if empty
        """
        return self.count == 0
    
    def get_size(self):
        """
        Get number of elements in hash table.
        
        Returns:
            int: Number of elements
        """
        return self.count
    
    def get_load_factor(self):
        """
        Get current load factor.
        
        Returns:
            float: Load factor (count / size)
        """
        return self.count / self.size if self.size > 0 else 0
    
    def __str__(self):
        """String representation of the hash table."""
        items = self.items()
        return f"HashTable({dict(items)})"
    
    def __len__(self):
        """Get length of hash table."""
        return self.count
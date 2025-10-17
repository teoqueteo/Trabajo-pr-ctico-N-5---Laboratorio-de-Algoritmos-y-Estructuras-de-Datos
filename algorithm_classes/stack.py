"""Stack implementation for recently viewed products."""


class StackNode:
    """Node for stack implementation."""
    
    def __init__(self, data):
        """
        Initialize stack node.
        
        Args:
            data: Data to store in the node
        """
        self.data = data
        self.next = None


class Stack:
    """Stack implementation for recently viewed products (LIFO)."""
    
    def __init__(self, max_size=5):
        """
        Initialize empty stack.
        
        Args:
            max_size (int): Maximum size of the stack (default: 5 for recently viewed)
        """
        self.top = None
        self.size = 0
        self.max_size = max_size
    
    def push(self, data):
        """
        Add an element to the top of the stack.
        If stack is at max capacity, remove the bottom element.
        
        Args:
            data: Data to add to the stack
        """
        new_node = StackNode(data)
        
        if self.size >= self.max_size:
            self._remove_bottom()
        
        new_node.next = self.top
        self.top = new_node
        self.size += 1
    
    def pop(self):
        """
        Remove and return the top element of the stack.
        
        Returns:
            Data from the top of the stack
            
        Raises:
            IndexError: If stack is empty
        """
        if self.is_empty():
            raise IndexError("Stack is empty")
        
        data = self.top.data
        self.top = self.top.next
        self.size -= 1
        return data
    
    def peek(self):
        """
        Return the top element without removing it.
        
        Returns:
            Data from the top of the stack
            
        Raises:
            IndexError: If stack is empty
        """
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.top.data
    
    def _remove_bottom(self):
        """Remove the bottom element from the stack."""
        if self.size <= 1:
            self.top = None
            self.size = 0
            return
        
        current = self.top
        while current.next and current.next.next:
            current = current.next
        
        current.next = None
        self.size -= 1
    
    def remove_item(self, data):
        """
        Remove a specific item from the stack.
        
        Args:
            data: Data to remove
            
        Returns:
            bool: True if item was removed, False if not found
        """
        if self.is_empty():
            return False
        
        if self.top.data == data:
            self.pop()
            return True
        
        current = self.top
        while current.next:
            if current.next.data == data:
                current.next = current.next.next
                self.size -= 1
                return True
            current = current.next
        
        return False
    
    def contains(self, data):
        """
        Check if stack contains a specific item.
        
        Args:
            data: Data to search for
            
        Returns:
            bool: True if item is in stack
        """
        current = self.top
        while current:
            if current.data == data:
                return True
            current = current.next
        return False
    
    def is_empty(self):
        """
        Check if stack is empty.
        
        Returns:
            bool: True if stack is empty
        """
        return self.top is None
    
    def is_full(self):
        """
        Check if stack is at maximum capacity.
        
        Returns:
            bool: True if stack is full
        """
        return self.size >= self.max_size
    
    def get_size(self):
        """
        Get the number of elements in the stack.
        
        Returns:
            int: Number of elements in the stack
        """
        return self.size
    
    def clear(self):
        """Clear all elements from the stack."""
        self.top = None
        self.size = 0
    
    def to_list(self):
        """
        Convert stack to list (top to bottom order).
        
        Returns:
            list: List representation of stack elements
        """
        result = []
        current = self.top
        while current:
            result.append(current.data)
            current = current.next
        return result
    
    def __str__(self):
        """String representation of the stack."""
        if self.is_empty():
            return "Stack: []"
        elements = self.to_list()
        return f"Stack: {elements}"
    
    def __len__(self):
        """Get length of stack."""
        return self.size
    
    def __iter__(self):
        """Make stack iterable."""
        current = self.top
        while current:
            yield current.data
            current = current.next
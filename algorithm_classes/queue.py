"""Queue implementation for order processing."""


class QueueNode:
    """Node for queue implementation."""
    
    def __init__(self, data):
        """
        Initialize queue node.
        
        Args:
            data: Data to store in the node
        """
        self.data = data
        self.next = None


class Queue:
    """Queue implementation for FIFO order processing."""
    
    def __init__(self):
        """Initialize empty queue."""
        self.front = None
        self.rear = None
        self.size = 0
    
    def enqueue(self, data):
        """
        Add an element to the rear of the queue.
        
        Args:
            data: Data to add to the queue
        """
        new_node = QueueNode(data)
        
        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
        
        self.size += 1
    
    def dequeue(self):
        """
        Remove and return the front element of the queue.
        
        Returns:
            Data from the front of the queue
            
        Raises:
            IndexError: If queue is empty
        """
        if self.is_empty():
            raise IndexError("Queue is empty")
        
        data = self.front.data
        self.front = self.front.next
        
        if self.front is None:
            self.rear = None
        
        self.size -= 1
        return data
    
    def peek(self):
        """
        Return the front element without removing it.
        
        Returns:
            Data from the front of the queue
            
        Raises:
            IndexError: If queue is empty
        """
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self.front.data
    
    def is_empty(self):
        """
        Check if queue is empty.
        
        Returns:
            bool: True if queue is empty
        """
        return self.front is None
    
    def get_size(self):
        """
        Get the number of elements in the queue.
        
        Returns:
            int: Number of elements in the queue
        """
        return self.size
    
    def clear(self):
        """Clear all elements from the queue."""
        self.front = None
        self.rear = None
        self.size = 0
    
    def to_list(self):
        """
        Convert queue to list (for display purposes).
        
        Returns:
            list: List representation of queue elements
        """
        result = []
        current = self.front
        while current:
            result.append(current.data)
            current = current.next
        return result
    
    def __str__(self):
        """String representation of the queue."""
        if self.is_empty():
            return "Queue: []"
        elements = self.to_list()
        return f"Queue: {elements}"
    
    def __len__(self):
        """Get length of queue."""
        return self.size
    
    def __iter__(self):
        """Make queue iterable."""
        current = self.front
        while current:
            yield current.data
            current = current.next
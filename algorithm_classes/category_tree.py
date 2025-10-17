"""N-ary Tree implementation for hierarchical product categorization."""


class CategoryNode:
    """Node for the hierarchical category tree."""
    
    def __init__(self, name, parent=None):
        """
        Initialize a category node.
        
        Args:
            name (str): Category name
            parent (CategoryNode): Parent node (None for root)
        """
        self.name = name
        self.parent = parent
        self.children = {}  # Dict for O(1) child lookup by name
        self.products = []  # List of product SKUs in this category
    
    def add_child(self, child_name):
        """
        Add a child category.
        
        Args:
            child_name (str): Name of the child category
            
        Returns:
            CategoryNode: The child node (new or existing)
        """
        if child_name not in self.children:
            self.children[child_name] = CategoryNode(child_name, self)
        return self.children[child_name]
    
    def get_child(self, child_name):
        """
        Get a child category by name.
        
        Args:
            child_name (str): Name of the child category
            
        Returns:
            CategoryNode or None: The child node if found
        """
        return self.children.get(child_name)
    
    def get_all_children(self):
        """
        Get all child categories.
        
        Returns:
            list: List of child CategoryNode objects
        """
        return list(self.children.values())
    
    def get_child_names(self):
        """
        Get names of all child categories.
        
        Returns:
            list: List of child category names
        """
        return list(self.children.keys())
    
    def add_product(self, sku):
        """
        Add a product SKU to this category.
        
        Args:
            sku (str): Product SKU
        """
        if sku not in self.products:
            self.products.append(sku)
    
    def remove_product(self, sku):
        """
        Remove a product SKU from this category.
        
        Args:
            sku (str): Product SKU
            
        Returns:
            bool: True if removed, False if not found
        """
        if sku in self.products:
            self.products.remove(sku)
            return True
        return False
    
    def get_full_path(self):
        """
        Get the full path from root to this node.
        
        Returns:
            list: List of category names from root to this node
        """
        path = []
        current = self
        while current and current.name:  # Skip root node with empty name
            path.append(current.name)
            current = current.parent
        return list(reversed(path))
    
    def get_path_string(self, separator="/"):
        """
        Get the full path as a string.
        
        Args:
            separator (str): Path separator (default: "/")
            
        Returns:
            str: Full path string
        """
        path = self.get_full_path()
        return separator.join(path) if path else ""
    
    def is_root(self):
        """Check if this is the root node."""
        return self.parent is None
    
    def is_leaf(self):
        """Check if this is a leaf node (no children)."""
        return len(self.children) == 0
    
    def get_total_products(self, include_subcategories=True):
        """
        Get total number of products in this category.
        
        Args:
            include_subcategories (bool): Include products from subcategories
            
        Returns:
            int: Total number of products
        """
        total = len(self.products)
        if include_subcategories:
            for child in self.children.values():
                total += child.get_total_products(include_subcategories=True)
        return total


class CategoryTree:
    """N-ary Tree implementation for hierarchical product categorization."""
    
    def __init__(self):
        """Initialize the category tree with a root node."""
        self.root = CategoryNode("")  # Root node with empty name
    
    def add_category_path(self, path, sku=None):
        """
        Add a category path to the tree.
        
        Args:
            path (str): Category path (e.g., "Comics/DC/Batman")
            sku (str): Product SKU to add to the final category (optional)
            
        Returns:
            CategoryNode: The final category node
        """
        if not path:
            return self.root
        
        categories = [cat.strip() for cat in path.split('/') if cat.strip()]
        current_node = self.root
        
        # Navigate/create the path
        for category in categories:
            current_node = current_node.add_child(category)
        
        # Add product to the final category if provided
        if sku:
            current_node.add_product(sku)
        
        return current_node
    
    def find_category(self, path):
        """
        Find a category by its path.
        
        Args:
            path (str): Category path (e.g., "Comics/DC/Batman")
            
        Returns:
            CategoryNode or None: The category node if found
        """
        if not path:
            return self.root
        
        categories = [cat.strip() for cat in path.split('/') if cat.strip()]
        current_node = self.root
        
        for category in categories:
            current_node = current_node.get_child(category)
            if current_node is None:
                return None
        
        return current_node
    
    def get_products_in_category(self, path, include_subcategories=True):
        """
        Get all products in a category.
        
        Args:
            path (str): Category path
            include_subcategories (bool): Include products from subcategories
            
        Returns:
            list: List of product SKUs
        """
        category = self.find_category(path)
        if not category:
            return []
        
        products = category.products.copy()
        
        if include_subcategories:
            # Recursively collect products from all subcategories
            for child in category.get_all_children():
                products.extend(self._collect_products_recursive(child))
        
        return products
    
    def _collect_products_recursive(self, node):
        """
        Recursively collect all products from a node and its children.
        
        Args:
            node (CategoryNode): Node to collect from
            
        Returns:
            list: List of product SKUs
        """
        products = node.products.copy()
        for child in node.get_all_children():
            products.extend(self._collect_products_recursive(child))
        return products
    
    def get_all_categories(self):
        """
        Get all category paths in the tree.
        
        Returns:
            list: List of category path strings
        """
        categories = []
        self._collect_categories_recursive(self.root, categories)
        return sorted(categories)
    
    def _collect_categories_recursive(self, node, categories):
        """
        Recursively collect all category paths.
        
        Args:
            node (CategoryNode): Current node
            categories (list): List to append category paths to
        """
        if not node.is_root():  # Skip root node
            categories.append(node.get_path_string())
        
        for child in node.get_all_children():
            self._collect_categories_recursive(child, categories)
    
    def get_subcategories(self, path):
        """
        Get direct subcategories of a category.
        
        Args:
            path (str): Category path
            
        Returns:
            list: List of subcategory names
        """
        category = self.find_category(path)
        if not category:
            return []
        return category.get_child_names()
    
    def remove_product(self, path, sku):
        """
        Remove a product from a category.
        
        Args:
            path (str): Category path
            sku (str): Product SKU
            
        Returns:
            bool: True if removed, False if not found
        """
        category = self.find_category(path)
        if category:
            return category.remove_product(sku)
        return False
    
    def move_product(self, old_path, new_path, sku):
        """
        Move a product from one category to another.
        
        Args:
            old_path (str): Current category path
            new_path (str): New category path
            sku (str): Product SKU
            
        Returns:
            bool: True if moved successfully
        """
        # Remove from old category
        if self.remove_product(old_path, sku):
            # Add to new category
            self.add_category_path(new_path, sku)
            return True
        return False
    
    def get_category_stats(self, path):
        """
        Get statistics for a category.
        
        Args:
            path (str): Category path
            
        Returns:
            dict: Statistics including product count, subcategory count, etc.
        """
        category = self.find_category(path)
        if not category:
            return None
        
        return {
            'name': category.name,
            'full_path': category.get_path_string(),
            'direct_products': len(category.products),
            'total_products': category.get_total_products(include_subcategories=True),
            'subcategories': len(category.children),
            'subcategory_names': category.get_child_names(),
            'is_leaf': category.is_leaf()
        }
    
    def display_tree(self, path="", max_depth=None, current_depth=0):
        """
        Generate a visual representation of the category tree.
        
        Args:
            path (str): Starting category path (empty for full tree)
            max_depth (int): Maximum depth to display (None for unlimited)
            current_depth (int): Current depth (used internally)
            
        Returns:
            str: Visual tree representation
        """
        category = self.find_category(path)
        if not category:
            return "Category not found"
        
        lines = []
        self._build_tree_display(category, lines, "", True, max_depth, current_depth)
        return "\n".join(lines)
    
    def _build_tree_display(self, node, lines, prefix, is_last, max_depth, current_depth):
        """
        Recursively build tree display.
        
        Args:
            node (CategoryNode): Current node
            lines (list): List to append display lines to
            prefix (str): Current line prefix
            is_last (bool): Whether this is the last child
            max_depth (int): Maximum depth to display
            current_depth (int): Current depth
        """
        if max_depth is not None and current_depth > max_depth:
            return
        
        # Skip root node in display
        if not node.is_root():
            connector = "+-- " if is_last else "+-- "
            product_count = f" ({node.get_total_products()} products)"
            lines.append(f"{prefix}{connector}{node.name}{product_count}")
            
            # Update prefix for children
            extension = "    " if is_last else "|   "
            new_prefix = prefix + extension
        else:
            new_prefix = ""
        
        # Display children
        children = list(node.children.values())
        for i, child in enumerate(children):
            is_last_child = (i == len(children) - 1)
            self._build_tree_display(child, lines, new_prefix, is_last_child, max_depth, current_depth + 1)
    
    def is_empty(self):
        """Check if the tree is empty (no categories)."""
        return len(self.root.children) == 0
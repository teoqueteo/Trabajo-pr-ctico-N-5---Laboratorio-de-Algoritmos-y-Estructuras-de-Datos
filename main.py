"""Main program with terminal menu interface for the comic book store system."""

import os
import sys
from store import Store


def clear_screen():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header():
    """Print the store header."""
    print("=" * 60)
    print("    NADIE SE SALVA SOLO - COMIC BOOK STORE SYSTEM")
    print("=" * 60)


def print_menu():
    """Print the main menu options."""
    print("\n MAIN MENU:")
    print("1.  Product Management")
    print("2.  Customer Management")
    print("3.  Order Management")
    print("4.  Recently Viewed Products")
    print("5.  Category Navigation")
    print("6.  Store Statistics")
    print("7.  Data Management")
    print("0.  Exit")
    print("-" * 40)


def product_menu(store):
    """Handle product management operations."""
    while True:
        clear_screen()
        print_header()
        print("\n PRODUCT MANAGEMENT:")
        print("1.  Add Product")
        print("2.  Search Product by SKU")
        print("3.  Search Product by Name")
        print("4.  Update Product Stock")
        print("5.  Update Product Price")
        print("6.  Update Product Name")
        print("7.  Update Product SKU")
        print("8.  Update Product Category Path")
        print("9.  Update Product Description")
        print("10. Delete Product")
        print("11. View All Products")
        print("12. View Low Stock Products")
        print("0.  Back to Main Menu")
        print("-" * 40)
        
        choice = input("Select option: ").strip()
        
        if choice == "1":
            print("\n[+] ADD NEW PRODUCT:")
            
            # Validate SKU
            sku = input("SKU: ").strip()
            if not sku:
                print("[ERROR] SKU cannot be empty!")
                input("Press Enter to continue...")
                continue
            
            # Validate name
            name = input("Name: ").strip()
            if not name:
                print("[ERROR] Name cannot be empty!")
                input("Press Enter to continue...")
                continue
            
            # Validate price
            try:
                price = float(input("Price: $"))
                if price <= 0:
                    print("[ERROR] Invalid price value!")
                    input("Press Enter to continue...")
                    continue
            except ValueError:
                print("[ERROR] Invalid price value!")
                input("Press Enter to continue...")
                continue
            
            # Validate stock
            try:
                stock = int(input("Stock: "))
                if stock < 0:
                    print("[ERROR] Invalid stock value!")
                    input("Press Enter to continue...")
                    continue
            except ValueError:
                print("[ERROR] Invalid stock value!")
                input("Press Enter to continue...")
                continue
            
            # Select category hierarchically
            print("\n[CATEGORY SELECTION]")
            category_path = select_category_hierarchical(store, "SELECT PRODUCT CATEGORY")
            if not category_path:
                print("[INFO] Product creation cancelled - no category selected.")
                input("Press Enter to continue...")
                continue
            
            description = input("\nDescription (optional): ").strip()
            
            success, message = store.add_product(sku, name, price, stock, category_path, description)
            print(f"{'[OK]' if success else '[ERROR]'} {message}")
            input("Press Enter to continue...")
        
        elif choice == "2":
            print("\n[?] SEARCH PRODUCT BY SKU:")
            sku = input("Enter SKU: ").strip()
            product = store.search_product(sku)
            if product:
                print(f"\n[OK] Product found:")
                print(f"Name: {product.name}")
                print(f"SKU: {product.sku}")
                print(f"Price: ${product.price}")
                print(f"Stock: {product.stock}")
                print(f"Category: {product.category_path}")
                print(f"Description: {product.description}")
            else:
                print("[ERROR] Product not found!")
            input("Press Enter to continue...")
        
        elif choice == "3":
            print("\n[?] SEARCH PRODUCT BY NAME:")
            name_query = input("Enter product name (partial match): ").strip()
            products = store.search_products_by_name(name_query)
            if products:
                print(f"\n[OK] Found {len(products)} product(s):")
                for i, product in enumerate(products, 1):
                    print(f"{i:2d}. {product.name} (SKU: {product.sku}) - ${product.price} - Stock: {product.stock}")
            else:
                print("[ERROR] No products found!")
            input("Press Enter to continue...")
        
        elif choice == "4":
            print("\n[*] UPDATE STOCK:")
            sku = input("Enter SKU: ").strip()
            product = store.search_product(sku)
            if not product:
                print("[ERROR] Product not found!")
                input("Press Enter to continue...")
                continue
            
            print(f"\nProduct: {product.name}")
            print(f"Current stock: {product.stock}")
            
            try:
                new_stock = int(input("New stock quantity: "))
                if new_stock < 0:
                    print("[ERROR] Invalid stock value!")
                    input("Press Enter to continue...")
                    continue
                success, message = store.update_product_stock(sku, new_stock)
                print(f"{'[OK]' if success else '[ERROR]'} {message}")
            except ValueError:
                print("[ERROR] Invalid stock value!")
            input("Press Enter to continue...")
        
        elif choice == "5":
            print("\n[$] UPDATE PRICE:")
            sku = input("Enter SKU: ").strip()
            product = store.search_product(sku)
            if not product:
                print("[ERROR] Product not found!")
                input("Press Enter to continue...")
                continue
            
            print(f"\nProduct: {product.name}")
            print(f"Current price: ${product.price}")
            
            try:
                new_price = float(input("New price: $"))
                if new_price <= 0:
                    print("[ERROR] Invalid price value!")
                    input("Press Enter to continue...")
                    continue
                success, message = store.update_product_price(sku, new_price)
                print(f"{'[OK]' if success else '[ERROR]'} {message}")
            except ValueError:
                print("[ERROR] Invalid price value!")
            input("Press Enter to continue...")
        
        elif choice == "6":
            print("\n[*] UPDATE PRODUCT NAME:")
            sku = input("Enter SKU: ").strip()
            product = store.search_product(sku)
            if not product:
                print("[ERROR] Product not found!")
                input("Press Enter to continue...")
                continue
            
            print(f"\nCurrent name: {product.name}")
            
            new_name = input("New name: ").strip()
            if new_name:
                success, message = store.update_product_name(sku, new_name)
                print(f"{'[OK]' if success else '[ERROR]'} {message}")
            else:
                print("[ERROR] Name cannot be empty!")
            input("Press Enter to continue...")
        
        elif choice == "7":
            print("\n[*] UPDATE PRODUCT SKU:")
            old_sku = input("Enter current SKU: ").strip()
            product = store.search_product(old_sku)
            if not product:
                print("[ERROR] Product not found!")
                input("Press Enter to continue...")
                continue
            
            print(f"\nProduct: {product.name}")
            print(f"Current SKU: {product.sku}")
            
            new_sku = input("New SKU: ").strip()
            if new_sku:
                success, message = store.update_product_sku(old_sku, new_sku)
                print(f"{'[OK]' if success else '[ERROR]'} {message}")
            else:
                print("[ERROR] SKU cannot be empty!")
            input("Press Enter to continue...")
        
        elif choice == "8":
            print("\n[*] UPDATE PRODUCT CATEGORY PATH:")
            sku = input("Enter SKU: ").strip()
            product = store.search_product(sku)
            if not product:
                print("[ERROR] Product not found!")
                input("Press Enter to continue...")
                continue
            
            print(f"\nProduct: {product.name}")
            print(f"Current category path: {product.category_path}")
            
            print("\n[CATEGORY SELECTION]")
            new_path = select_category_hierarchical(store, "SELECT NEW CATEGORY FOR PRODUCT")
            if new_path:
                success, message = store.update_product_category_path(sku, new_path)
                print(f"{'[OK]' if success else '[ERROR]'} {message}")
            else:
                print("[INFO] Category path update cancelled.")
            input("Press Enter to continue...")
        
        elif choice == "9":
            print("\n[*] UPDATE PRODUCT DESCRIPTION:")
            sku = input("Enter SKU: ").strip()
            product = store.search_product(sku)
            if not product:
                print("[ERROR] Product not found!")
                input("Press Enter to continue...")
                continue
            
            print(f"\nProduct: {product.name}")
            print(f"Current description: {product.description}")
            
            new_description = input("New description: ").strip()
            success, message = store.update_product_description(sku, new_description)
            print(f"{'[OK]' if success else '[ERROR]'} {message}")
            input("Press Enter to continue...")
        
        elif choice == "10":
            print("\n[X] DELETE PRODUCT:")
            sku = input("Enter SKU: ").strip()
            product = store.search_product(sku)
            if not product:
                print("[ERROR] Product not found!")
                input("Press Enter to continue...")
                continue
            
            print(f"\nProduct: {product.name}")
            confirm = input(f"Are you sure you want to delete this product? (y/N): ").strip().lower()
            if confirm == 'y':
                success, message = store.delete_product(sku)
                print(f"{'[OK]' if success else '[ERROR]'} {message}")
            else:
                print("[ERROR] Deletion cancelled.")
            input("Press Enter to continue...")
        
        elif choice == "11":
            print("\n[LIST] ALL PRODUCTS:")
            products = store.get_all_products()
            if products:
                print("\n" + "=" * 120)
                print(f"{'#':<3} {'SKU':<10} {'Name':<25} {'Price':<8} {'Stock':<6} {'Category':<25} {'Description':<30}")
                print("=" * 120)
                for i, product in enumerate(products, 1):
                    desc = product.description[:27] + "..." if len(product.description) > 30 else product.description
                    category = product.category_path[:22] + "..." if len(product.category_path) > 25 else product.category_path
                    name = product.name[:22] + "..." if len(product.name) > 25 else product.name
                    print(f"{i:<3} {product.sku:<10} {name:<25} ${product.price:<7.2f} {product.stock:<6} {category:<25} {desc:<30}")
                print("=" * 120)
            else:
                print("No products in store.")
            input("Press Enter to continue...")
        
        elif choice == "12":
            print("\n[!] LOW STOCK PRODUCTS:")
            try:
                threshold_input = input("Enter stock threshold (default: 5): ").strip()
                if threshold_input:
                    threshold = int(threshold_input)
                    if threshold < 0:
                        print("[ERROR] Invalid threshold value!")
                        input("Press Enter to continue...")
                        continue
                else:
                    threshold = 5
                
                low_stock = store.get_low_stock_products(threshold)
                if low_stock:
                    print(f"\nProducts with stock <= {threshold}:")
                    for product in low_stock:
                        print(f"[!]  {product.name} (SKU: {product.sku}) - Stock: {product.stock}")
                else:
                    print("[OK] No products with low stock.")
            except ValueError:
                print("[ERROR] Invalid threshold value!")
            input("Press Enter to continue...")
        
        elif choice == "0":
            break
        
        else:
            print("[ERROR] Invalid option!")
            input("Press Enter to continue...")


def customer_menu(store):
    """Handle customer management operations."""
    while True:
        clear_screen()
        print_header()
        print("\n CUSTOMER MANAGEMENT:")
        print("1. Add Customer")
        print("2. Search Customer by ID")
        print("3. Search Customer by Name")
        print("4. View All Customers")
        print("5. Delete Customer")
        print("0. Back to Main Menu")
        print("-" * 40)
        
        choice = input("Select option: ").strip()
        
        if choice == "1":
            print("\n[+] ADD NEW CUSTOMER:")
            
            # Validate name
            name = input("Name: ").strip()
            if not name:
                print("[ERROR] Name cannot be empty!")
                input("Press Enter to continue...")
                continue
            
            # Validate email
            email = input("Email: ").strip()
            if not email:
                print("[ERROR] Email cannot be empty!")
                input("Press Enter to continue...")
                continue
            
            # Check email format before asking for phone
            if not store._validate_email(email):
                print("[ERROR] Invalid email format!")
                input("Press Enter to continue...")
                continue
            
            phone = input("Phone (optional): ").strip()
            
            success, message = store.add_customer(name, email, phone)
            print(f"{'[OK]' if success else '[ERROR]'} {message}")
            input("Press Enter to continue...")
        
        elif choice == "2":
            print("\n[?] SEARCH CUSTOMER BY ID:")
            customer_id = input("Enter Customer ID: ").strip()
            customer = store.search_customer(customer_id)
            if customer:
                print(f"\n[OK] Customer found:")
                print(f"ID: {customer.customer_id}")
                print(f"Name: {customer.name}")
                print(f"Email: {customer.email}")
                print(f"Phone: {customer.phone}")
            else:
                print("[ERROR] Customer not found!")
            input("Press Enter to continue...")
        
        elif choice == "3":
            print("\n[?] SEARCH CUSTOMER BY NAME:")
            name_query = input("Enter customer name (partial match): ").strip()
            customers = store.search_customers_by_name(name_query)
            if customers:
                print(f"\n[OK] Found {len(customers)} customer(s):")
                for i, customer in enumerate(customers, 1):
                    print(f"{i:2d}. {customer.name} (ID: {customer.customer_id}) - {customer.email}")
            else:
                print("[ERROR] No customers found!")
            input("Press Enter to continue...")
        
        elif choice == "4":
            print("\n[LIST] ALL CUSTOMERS:")
            customers = store.get_all_customers()
            if customers:
                print("\n" + "=" * 100)
                print(f"{'#':<3} {'Customer ID':<12} {'Name':<25} {'Email':<30} {'Phone':<20}")
                print("=" * 100)
                for i, customer in enumerate(customers, 1):
                    name = customer.name[:22] + "..." if len(customer.name) > 25 else customer.name
                    email = customer.email[:27] + "..." if len(customer.email) > 30 else customer.email
                    phone = customer.phone[:17] + "..." if len(customer.phone) > 20 else customer.phone
                    print(f"{i:<3} {customer.customer_id:<12} {name:<25} {email:<30} {phone:<20}")
                print("=" * 100)
            else:
                print("No customers registered.")
            input("Press Enter to continue...")
        
        elif choice == "5":
            print("\n[X] DELETE CUSTOMER:")
            customer_id = input("Enter Customer ID: ").strip()
            customer = store.search_customer(customer_id)
            if not customer:
                print("[ERROR] Customer not found!")
                input("Press Enter to continue...")
                continue
            
            print(f"\nCustomer: {customer.name} ({customer.email})")
            confirm = input(f"Are you sure you want to delete this customer? (y/N): ").strip().lower()
            if confirm == 'y':
                success, message = store.delete_customer(customer_id)
                print(f"{'[OK]' if success else '[ERROR]'} {message}")
            else:
                print("[ERROR] Deletion cancelled.")
            input("Press Enter to continue...")
        
        elif choice == "0":
            break
        
        else:
            print("[ERROR] Invalid option!")
            input("Press Enter to continue...")


def order_menu(store):
    """Handle order management operations."""
    while True:
        clear_screen()
        print_header()
        print("\n ORDER MANAGEMENT:")
        print("1. Create New Order")
        print("2. Process Next Order")
        print("3. View Pending Orders")
        print("4. View Next Order")
        print("5. Delete Order")
        print("0. Back to Main Menu")
        print("-" * 40)
        
        choice = input("Select option: ").strip()
        
        if choice == "1":
            print("\n[+] CREATE NEW ORDER:")
            customer_id = input("Customer ID: ").strip()
            
            customer = store.search_customer(customer_id)
            if not customer:
                print("[ERROR] Customer not found!")
                input("Press Enter to continue...")
                continue
            
            items = []
            print("\nAdd items to order (enter empty SKU to finish):")
            while True:
                sku = input("Product SKU: ").strip()
                if not sku:
                    break
                
                product = store.search_product(sku)
                if not product:
                    print("[ERROR] Product not found!")
                    continue
                
                try:
                    quantity = int(input(f"Quantity for {product.name} (Available: {product.stock}): "))
                    if quantity <= 0:
                        print("[ERROR] Quantity must be positive!")
                        continue
                    
                    # Check stock immediately
                    if product.stock < quantity:
                        print(f"[ERROR] Insufficient stock for {product.name}. Available: {product.stock}, Requested: {quantity}")
                        continue
                    
                    items.append({'sku': sku, 'quantity': quantity})
                    print(f"[OK] Added {quantity}x {product.name}")
                except ValueError:
                    print("[ERROR] Invalid quantity!")
            
            if items:
                # Consolidate duplicate items
                consolidated_items = {}
                for item in items:
                    sku = item['sku']
                    quantity = item['quantity']
                    if sku in consolidated_items:
                        consolidated_items[sku] += quantity
                    else:
                        consolidated_items[sku] = quantity
                
                # Convert back to list format
                final_items = [{'sku': sku, 'quantity': qty} for sku, qty in consolidated_items.items()]
                
                # Show order summary
                print("\n[ORDER SUMMARY]")
                total_preview = 0
                for item in final_items:
                    product = store.search_product(item['sku'])
                    if product:
                        subtotal = item['quantity'] * product.price
                        total_preview += subtotal
                        print(f"  - {item['quantity']}x {product.name} @ ${product.price:.2f} each = ${subtotal:.2f}")
                print(f"Total: ${total_preview:.2f}")
                
                # Final stock validation for consolidated quantities
                final_stock_check = True
                for item in final_items:
                    product = store.search_product(item['sku'])
                    if product and product.stock < item['quantity']:
                        print(f"[ERROR] After consolidation: Insufficient stock for {product.name}. Available: {product.stock}, Required: {item['quantity']}")
                        final_stock_check = False
                
                if not final_stock_check:
                    print("[ERROR] Order cannot be created due to insufficient stock after consolidating duplicate items.")
                else:
                    # Confirmation
                    confirm = input("\nDo you want to create this order? (y/N): ").strip().lower()
                    if confirm == 'y':
                        success, message = store.create_order(customer_id, final_items)
                        print(f"{'[OK]' if success else '[ERROR]'} {message}")
                    else:
                        print("[INFO] Order creation cancelled.")
            else:
                print("[ERROR] No items added to order!")
            input("Press Enter to continue...")
        
        elif choice == "2":
            print("\n PROCESS NEXT ORDER:")
            order = store.get_next_order()
            if not order:
                print("[ERROR] No orders to process.")
                input("Press Enter to continue...")
                continue
            
            # Show order details
            print(f"\nNext order to process:")
            print(f"Order ID: {order.order_id}")
            print(f"Customer: {order.customer_id}")
            print(f"Status: {order.status}")
            print(f"\nItems:")
            for item in order.items:
                product = store.search_product(item['sku'])
                product_name = product.name if product else item['sku']
                print(f"  - {item['quantity']}x {product_name} @ ${item['price']:.2f} each")
            print(f"\nTotal: ${order.total_amount:.2f}")
            
            # Confirmation
            confirm = input(f"\nDo you want to process order {order.order_id}? (y/N): ").strip().lower()
            if confirm == 'y':
                success, message = store.process_next_order()
                print(f"{'[OK]' if success else '[ERROR]'} {message}")
            else:
                print("[INFO] Order processing cancelled.")
            input("Press Enter to continue...")
        
        elif choice == "3":
            print("\n PENDING ORDERS:")
            orders = store.get_pending_orders()
            if orders:
                print("\n" + "=" * 100)
                print(f"{'#':<3} {'Order ID':<10} {'Customer ID':<12} {'Total':<10} {'Status':<10}")
                print("=" * 100)
                for i, order in enumerate(orders, 1):
                    print(f"{i:<3} {order.order_id:<10} {order.customer_id:<12} ${order.total_amount:<9.2f} {order.status:<10}")
                    
                    # Show items as bullet points
                    print("    Items:")
                    for item in order.items:
                        product = store.search_product(item['sku'])
                        if product:
                            print(f"      • {item['quantity']}x {product.name}")
                        else:
                            print(f"      • {item['quantity']}x {item['sku']}")
                    print()  # Empty line between orders
                print("=" * 100)
            else:
                print("No pending orders.")
            input("Press Enter to continue...")
        
        elif choice == "4":
            print("\n NEXT ORDER:")
            order = store.get_next_order()
            if order:
                print(f"Order ID: {order.order_id}")
                print(f"Customer: {order.customer_id}")
                print(f"Status: {order.status}")
                print(f"\nItems:")
                for item in order.items:
                    product = store.search_product(item['sku'])
                    product_name = product.name if product else item['sku']
                    print(f"  - {item['quantity']}x {product_name} @ ${item['price']:.2f} each")
                print(f"\nTotal: ${order.total_amount:.2f}")
            else:
                print("No orders in queue.")
            input("Press Enter to continue...")
        
        elif choice == "5":
            print("\n[X] DELETE ORDER:")
            orders = store.get_pending_orders()
            if not orders:
                print("[ERROR] No orders to delete.")
                input("Press Enter to continue...")
                continue
            
            print("\nPending Orders:")
            for i, order in enumerate(orders, 1):
                print(f"{i:2d}. {order.order_id} - Customer: {order.customer_id} - Total: ${order.total_amount:.2f}")
            
            try:
                choice_num = int(input("\nEnter order number to delete (0 to cancel): "))
                if choice_num == 0:
                    print("[INFO] Deletion cancelled.")
                elif 1 <= choice_num <= len(orders):
                    order_to_delete = orders[choice_num - 1]
                    confirm = input(f"Are you sure you want to delete order {order_to_delete.order_id}? (y/N): ").strip().lower()
                    if confirm == 'y':
                        success, message = store.delete_order(order_to_delete.order_id)
                        print(f"{'[OK]' if success else '[ERROR]'} {message}")
                    else:
                        print("[INFO] Deletion cancelled.")
                else:
                    print("[ERROR] Invalid order number!")
            except ValueError:
                print("[ERROR] Invalid input!")
            input("Press Enter to continue...")
        
        elif choice == "0":
            break
        
        else:
            print("[ERROR] Invalid option!")
            input("Press Enter to continue...")


def recently_viewed_menu(store):
    """Handle recently viewed products operations."""
    while True:
        clear_screen()
        print_header()
        print("\n RECENTLY VIEWED PRODUCTS:")
        print("1. Add Product to Recently Viewed")
        print("2. View Customer's Recently Viewed Products")
        print("3. Delete Product from Recently Viewed")
        print("0. Back to Main Menu")
        print("-" * 40)
        
        choice = input("Select option: ").strip()
        
        if choice == "1":
            print("\n[+] ADD TO RECENTLY VIEWED:")
            customer_id = input("Customer ID: ").strip()
            
            # Check if customer exists
            customer = store.search_customer(customer_id)
            if not customer:
                print("[ERROR] Customer not found!")
                input("Press Enter to continue...")
                continue
            
            # Show current recently viewed products
            success, current_products, customer_name = store.get_recently_viewed(customer_id)
            if success and current_products:
                print(f"\nCurrent recently viewed products for {customer_name}:")
                for i, product in enumerate(current_products, 1):
                    print(f"{i:2d}. {product.name} (SKU: {product.sku})")
            else:
                print(f"\n{customer_name} has no recently viewed products yet.")
            
            sku = input("\nProduct SKU to add: ").strip()
            if not sku:
                print("[ERROR] SKU cannot be empty!")
                input("Press Enter to continue...")
                continue
            
            # Check if product exists
            product = store.search_product(sku)
            if not product:
                print("[ERROR] Product not found!")
                input("Press Enter to continue...")
                continue
            
            # Show what will be added
            print(f"\nProduct to add: {product.name} (SKU: {product.sku})")
            
            # Confirmation
            confirm = input(f"Add this product to {customer_name}'s recently viewed? (y/N): ").strip().lower()
            if confirm == 'y':
                success, message = store.add_to_recently_viewed(customer_id, sku)
                print(f"{'[OK]' if success else '[ERROR]'} {message}")
            else:
                print("[INFO] Addition cancelled.")
            input("Press Enter to continue...")
        
        elif choice == "2":
            print("\n VIEW RECENTLY VIEWED PRODUCTS:")
            customer_id = input("Enter Customer ID: ").strip()
            success, data, customer_name = store.get_recently_viewed(customer_id)
            
            if not success:
                print(f"[ERROR] {data}")  # data contains error message
            elif not data:  # Customer found but no products
                print(f"[INFO] Customer {customer_name} has no recently viewed products.")
            else:
                print(f"\nRecently viewed by {customer_name} ({customer_id}):")
                for i, product in enumerate(data, 1):
                    print(f"{i:2d}. {product.name} (SKU: {product.sku})")
            input("Press Enter to continue...")
        
        elif choice == "3":
            print("\n[X] DELETE FROM RECENTLY VIEWED:")
            customer_id = input("Enter Customer ID: ").strip()
            success, data, customer_name = store.get_recently_viewed(customer_id)
            
            if not success:
                print(f"[ERROR] {data}")
                input("Press Enter to continue...")
                continue
            elif not data:
                print(f"[INFO] Customer {customer_name} has no recently viewed products.")
                input("Press Enter to continue...")
                continue
            
            print(f"\nRecently viewed products for {customer_name}:")
            for i, product in enumerate(data, 1):
                print(f"{i:2d}. {product.name} (SKU: {product.sku})")
            
            try:
                choice_num = int(input("\nEnter product number to delete (0 to cancel): "))
                if choice_num == 0:
                    print("[INFO] Deletion cancelled.")
                elif 1 <= choice_num <= len(data):
                    product_to_delete = data[choice_num - 1]
                    confirm = input(f"Remove '{product_to_delete.name}' from {customer_name}'s recently viewed? (y/N): ").strip().lower()
                    if confirm == 'y':
                        success, message = store.remove_from_recently_viewed(customer_id, product_to_delete.sku)
                        print(f"{'[OK]' if success else '[ERROR]'} {message}")
                    else:
                        print("[INFO] Deletion cancelled.")
                else:
                    print("[ERROR] Invalid product number!")
            except ValueError:
                print("[ERROR] Invalid input!")
            input("Press Enter to continue...")
        
        elif choice == "0":
            break
        
        else:
            print("[ERROR] Invalid option!")
            input("Press Enter to continue...")


def category_menu(store):
    """Handle category navigation operations with hierarchical browsing."""
    current_path = ""  # Current category path
    
    while True:
        clear_screen()
        print_header()
        
        # Display breadcrumb navigation
        if current_path:
            breadcrumb = " > ".join(["Home"] + current_path.split('/'))
            print(f"\nBreadcrumb: {breadcrumb}")
        else:
            print(f"\nBreadcrumb: Home")
        
        print("\n CATEGORY NAVIGATION:")
        print("1. Browse Categories (Hierarchical)")
        print("2. View Category Tree Structure")
        print("3. Search Products by Category")
        print("4. Category Statistics")
        print("5. Navigate to Specific Category")
        print("6. Create New Category")
        print("7. Delete Category")
        if current_path:
            print("8. Go Up One Level")
            print("9. Go to Home (Root)")
        print("0. Back to Main Menu")
        print("-" * 40)
        
        choice = input("Select option: ").strip()
        
        if choice == "1":
            current_path = browse_categories_hierarchical(store, current_path)
        
        elif choice == "2":
            display_category_tree_structure(store, current_path)
        
        elif choice == "3":
            search_products_by_category(store)
        
        elif choice == "4":
            display_category_statistics(store, current_path)
        
        elif choice == "5":
            current_path = navigate_to_specific_category(store)
        
        elif choice == "6":
            create_category_interactive(store)
        
        elif choice == "7":
            delete_category_interactive(store)
        
        elif choice == "8" and current_path:
            # Go up one level
            path_parts = current_path.split('/')
            if len(path_parts) > 1:
                current_path = '/'.join(path_parts[:-1])
            else:
                current_path = ""
        
        elif choice == "9" and current_path:
            current_path = ""
        
        elif choice == "0":
            break
        
        else:
            print("[ERROR] Invalid option!")
            input("Press Enter to continue...")


def browse_categories_hierarchical(store, current_path):
    """Browse categories in a hierarchical manner."""
    while True:
        clear_screen()
        print_header()
        
        # Display current location
        if current_path:
            breadcrumb = " > ".join(["Home"] + current_path.split('/'))
            print(f"\nCurrent Location: {breadcrumb}")
        else:
            print(f"\nCurrent Location: Home")
        
        # Get subcategories and products in current category
        subcategories = store.get_subcategories(current_path)
        products = store.get_products_by_category(current_path, include_subcategories=False)
        
        print("\n BROWSE CATEGORIES:")
        
        # Display subcategories
        if subcategories:
            print("[FOLDERS] Subcategories:")
            for i, subcat in enumerate(subcategories, 1):
                stats = store.get_category_stats(f"{current_path}/{subcat}" if current_path else subcat)
                total_products = stats['total_products'] if stats else 0
                print(f"{i:2d}. [FOLDER] {subcat} ({total_products} products)")
        
        # Display products in current category
        if products:
            print(f"\n[PRODUCTS] Products in this category ({len(products)}):")
            for i, product in enumerate(products, 1):
                print(f"    {i:2d}. {product.name} (SKU: {product.sku}) - ${product.price:.2f} - Stock: {product.stock}")
        
        if not subcategories and not products:
            print("No subcategories or products in this category.")
        
        print("\nOptions:")
        if subcategories:
            print("Enter number to navigate to subcategory")
        if current_path:
            print("U - Go up one level")
        print("H - Go to Home")
        print("B - Back to category menu")
        print("-" * 40)
        
        choice = input("Select option: ").strip().lower()
        
        if choice == 'b':
            return current_path
        elif choice == 'h':
            current_path = ""
        elif choice == 'u' and current_path:
            path_parts = current_path.split('/')
            if len(path_parts) > 1:
                current_path = '/'.join(path_parts[:-1])
            else:
                current_path = ""
        elif choice.isdigit():
            num = int(choice)
            if 1 <= num <= len(subcategories):
                selected_subcat = subcategories[num - 1]
                current_path = f"{current_path}/{selected_subcat}" if current_path else selected_subcat
            else:
                print("[ERROR] Invalid category number!")
                input("Press Enter to continue...")
        else:
            print("[ERROR] Invalid option!")
            input("Press Enter to continue...")


def display_category_tree_structure(store, current_path):
    """Display the category tree structure."""
    clear_screen()
    print_header()
    
    if current_path:
        print(f"\n CATEGORY TREE STRUCTURE (from {current_path}):")
    else:
        print(f"\n COMPLETE CATEGORY TREE STRUCTURE:")
    
    tree_display = store.display_category_tree(current_path, max_depth=5)
    if tree_display.strip():
        print(tree_display)
    else:
        print("No categories found.")
    
    input("\nPress Enter to continue...")


def search_products_by_category(store):
    """Search for products by category path."""
    clear_screen()
    print_header()
    
    print("\n[?] SEARCH PRODUCTS BY CATEGORY:")
    category = input("Enter category path (e.g., Comics/DC): ").strip()
    
    if not category:
        print("[ERROR] Category path cannot be empty!")
        input("Press Enter to continue...")
        return
    
    include_subcats = input("Include subcategories? (y/N): ").strip().lower() == 'y'
    products = store.get_products_by_category(category, include_subcategories=include_subcats)
    
    if products:
        scope = "and subcategories" if include_subcats else "only"
        print(f"\nProducts in '{category}' ({scope}):")
        print("\n" + "=" * 100)
        print(f"{'#':<3} {'SKU':<10} {'Name':<30} {'Price':<8} {'Stock':<6} {'Category':<25}")
        print("=" * 100)
        for i, product in enumerate(products, 1):
            name = product.name[:27] + "..." if len(product.name) > 30 else product.name
            category_display = product.category_path[:22] + "..." if len(product.category_path) > 25 else product.category_path
            print(f"{i:<3} {product.sku:<10} {name:<30} ${product.price:<7.2f} {product.stock:<6} {category_display:<25}")
        print("=" * 100)
    else:
        print(f"No products found in category '{category}'.")
    
    input("Press Enter to continue...")


def display_category_statistics(store, current_path):
    """Display statistics for the current category."""
    clear_screen()
    print_header()
    
    if current_path:
        print(f"\n CATEGORY STATISTICS: {current_path}")
        stats = store.get_category_stats(current_path)
        if stats:
            print(f"Category Name: {stats['name']}")
            print(f"Full Path: {stats['full_path']}")
            print(f"Direct Products: {stats['direct_products']}")
            print(f"Total Products (including subcategories): {stats['total_products']}")
            print(f"Subcategories: {stats['subcategories']}")
            
            if stats['subcategory_names']:
                print(f"Subcategory Names: {', '.join(stats['subcategory_names'])}")
            
            print(f"Is Leaf Category: {'Yes' if stats['is_leaf'] else 'No'}")
        else:
            print("Category not found.")
    else:
        print(f"\n OVERALL CATEGORY STATISTICS:")
        all_categories = store.get_all_categories()
        root_subcats = store.get_subcategories("")
        total_products = len(store.get_all_products())
        
        print(f"Total Categories: {len(all_categories)}")
        print(f"Root Categories: {len(root_subcats)}")
        print(f"Total Products: {total_products}")
        
        if root_subcats:
            print(f"\nRoot Categories:")
            for subcat in root_subcats:
                stats = store.get_category_stats(subcat)
                if stats:
                    print(f"  - {subcat}: {stats['total_products']} products")
    
    input("Press Enter to continue...")


def navigate_to_specific_category(store):
    """Navigate directly to a specific category."""
    clear_screen()
    print_header()
    
    print("\n NAVIGATE TO SPECIFIC CATEGORY:")
    print("Available categories:")
    categories = store.get_all_categories()
    
    if categories:
        for i, category in enumerate(categories, 1):
            stats = store.get_category_stats(category)
            product_count = stats['total_products'] if stats else 0
            print(f"{i:2d}. {category} ({product_count} products)")
        
        try:
            choice = int(input(f"\nEnter category number (1-{len(categories)}) or 0 to cancel: "))
            if choice == 0:
                return ""
            elif 1 <= choice <= len(categories):
                return categories[choice - 1]
            else:
                print("[ERROR] Invalid category number!")
        except ValueError:
            print("[ERROR] Invalid input!")
    else:
        print("No categories found.")
    
    input("Press Enter to continue...")
    return ""


def create_category_interactive(store):
    """Interactive category creation with hierarchical browsing."""
    clear_screen()
    print_header()
    
    print("\n[+] CREATE NEW CATEGORY:")
    print("Choose how you want to create a new category:")
    print("1. Create Root Category (top-level category)")
    print("2. Create Subcategory (under existing category)")
    print("0. Cancel")
    print("-" * 40)
    
    choice = input("Select option: ").strip()
    
    if choice == "0":
        print("[INFO] Category creation cancelled.")
        input("Press Enter to continue...")
        return
    elif choice == "1":
        # Create root category directly
        parent_path = ""
        print("\n[ROOT CATEGORY CREATION]")
        print("Creating a new top-level category at the root of the category tree.")
    elif choice == "2":
        # Select parent category hierarchically
        print("\n[SUBCATEGORY CREATION]")
        parent_path = select_category_hierarchical(store, "SELECT PARENT CATEGORY")
        if parent_path is None:
            print("[INFO] Category creation cancelled.")
            input("Press Enter to continue...")
            return
    else:
        print("[ERROR] Invalid option!")
        input("Press Enter to continue...")
        return
    
    # Get new category name
    new_category_name = input("\nEnter new category name: ").strip()
    if not new_category_name:
        print("[ERROR] Category name cannot be empty!")
        input("Press Enter to continue...")
        return
    
    # Validate category name (no special characters)
    if '/' in new_category_name:
        print("[ERROR] Category name cannot contain '/' character!")
        input("Press Enter to continue...")
        return
    
    # Build full path
    if parent_path:
        full_path = f"{parent_path}/{new_category_name}"
    else:
        full_path = new_category_name
    
    # Show confirmation
    print(f"\n[CATEGORY CREATION SUMMARY]")
    print(f"Category to create: '{full_path}'")
    if parent_path:
        print(f"Type: Subcategory")
        print(f"Parent category: '{parent_path}'")
        print(f"Full path: {parent_path}/{new_category_name}")
    else:
        print(f"Type: Root Category")
        print(f"Location: Top-level (root of category tree)")
        print(f"Full path: {new_category_name}")
    
    confirm = input(f"\nDo you want to create this category? (y/N): ").strip().lower()
    if confirm == 'y':
        success, message = store.create_category(full_path)
        print(f"{'[OK]' if success else '[ERROR]'} {message}")
        if success and not parent_path:
            print(f"[INFO] Root category '{new_category_name}' is now available for creating subcategories.")
    else:
        print("[INFO] Category creation cancelled.")
    
    input("Press Enter to continue...")


def delete_category_interactive(store):
    """Interactive category deletion with hierarchical selection."""
    clear_screen()
    print_header()
    
    print("\n[X] DELETE CATEGORY:")
    print("Choose which type of category you want to delete:")
    print("1. Delete Root Category (top-level category)")
    print("2. Delete Subcategory (category under another category)")
    print("0. Cancel")
    print("-" * 40)
    
    choice = input("Select option: ").strip()
    
    if choice == "0":
        print("[INFO] Category deletion cancelled.")
        input("Press Enter to continue...")
        return
    elif choice == "1":
        # Delete root category - show list of root categories
        print("\n[ROOT CATEGORY DELETION]")
        print("WARNING: Deleting a root category will affect the entire category tree!")
        category_to_delete = select_root_category_for_deletion(store)
        if not category_to_delete:
            print("[INFO] Category deletion cancelled.")
            input("Press Enter to continue...")
            return
    elif choice == "2":
        # Delete subcategory - use hierarchical selection
        print("\n[SUBCATEGORY DELETION]")
        category_to_delete = select_category_hierarchical(store, "SELECT SUBCATEGORY TO DELETE")
        if not category_to_delete:
            print("[INFO] Category deletion cancelled.")
            input("Press Enter to continue...")
            return
        # Ensure it's not a root category
        if '/' not in category_to_delete:
            print("[ERROR] Selected category is a root category. Use option 1 for root category deletion.")
            input("Press Enter to continue...")
            return
    else:
        print("[ERROR] Invalid option!")
        input("Press Enter to continue...")
        return
    
    # Get category information
    stats = store.get_category_stats(category_to_delete)
    if not stats:
        print("[ERROR] Category not found!")
        input("Press Enter to continue...")
        return
    
    # Determine if this is a root category or subcategory
    is_root_category = '/' not in category_to_delete
    path_parts = category_to_delete.split('/')
    parent_path = '/'.join(path_parts[:-1]) if len(path_parts) > 1 else "Uncategorized"
    
    # Show deletion impact with enhanced information
    print(f"\n[CATEGORY DELETION SUMMARY]")
    print(f"Category to delete: '{category_to_delete}'")
    
    if is_root_category:
        print(f"Type: ROOT CATEGORY")
        print(f"Impact: This will delete the ENTIRE category tree under '{category_to_delete}'")
        print(f"Products destination: Uncategorized (root level)")
    else:
        print(f"Type: SUBCATEGORY")
        print(f"Parent category: '{parent_path}'")
        print(f"Products destination: '{parent_path}'")
    
    print(f"\nDeletion Details:")
    print(f"  - Direct products in this category: {stats['direct_products']}")
    print(f"  - Total products (including subcategories): {stats['total_products']}")
    print(f"  - Subcategories to be deleted: {stats['subcategories']}")
    
    if stats['subcategory_names']:
        print(f"  - Subcategory names: {', '.join(stats['subcategory_names'])}")
    
    if is_root_category:
        print(f"\n[!] ROOT CATEGORY DELETION WARNING:")
        print(f"  - This will delete ALL {stats['subcategories']} subcategories")
        print(f"  - ALL {stats['total_products']} products will be moved to 'Uncategorized'")
        print(f"  - This action cannot be undone!")
        confirm_text = f"TYPE 'DELETE ROOT' to confirm deletion of root category '{category_to_delete}'"
        user_input = input(f"\n{confirm_text}: ").strip()
        confirmed = user_input == "DELETE ROOT"
    else:
        print(f"\n[!] SUBCATEGORY DELETION WARNING:")
        print(f"  - All subcategories will also be deleted")
        print(f"  - Products will be moved to parent category '{parent_path}'")
        confirm = input(f"\nAre you sure you want to delete subcategory '{category_to_delete}'? (y/N): ").strip().lower()
        confirmed = confirm == 'y'
    
    if confirmed:
        success, message = store.delete_category(category_to_delete)
        print(f"{'[OK]' if success else '[ERROR]'} {message}")
        if success and is_root_category:
            print(f"[INFO] Root category '{category_to_delete}' and all its subcategories have been deleted.")
            print(f"[INFO] All products have been moved to 'Uncategorized' category.")
    else:
        print("[INFO] Category deletion cancelled.")
    
    input("Press Enter to continue...")


def select_root_category_for_deletion(store):
    """
    Select a root category for deletion.
    
    Args:
        store: Store instance
        
    Returns:
        str: Selected root category name, or None if cancelled
    """
    clear_screen()
    print_header()
    
    print("\n SELECT ROOT CATEGORY TO DELETE:")
    print("WARNING: Root category deletion will affect ALL subcategories and products!")
    
    # Get all root categories (categories without '/' in their path)
    all_categories = store.get_all_categories()
    root_categories = [cat for cat in all_categories if '/' not in cat]
    
    if not root_categories:
        print("No root categories found.")
        input("Press Enter to continue...")
        return None
    
    print(f"\nAvailable root categories:")
    for i, root_cat in enumerate(root_categories, 1):
        stats = store.get_category_stats(root_cat)
        total_products = stats['total_products'] if stats else 0
        subcategories = stats['subcategories'] if stats else 0
        print(f"{i:2d}. {root_cat} ({total_products} products, {subcategories} subcategories)")
    
    print("\nOptions:")
    print("0. Cancel deletion")
    print("-" * 40)
    
    try:
        choice = int(input("Select root category number to delete: "))
        if choice == 0:
            return None
        elif 1 <= choice <= len(root_categories):
            return root_categories[choice - 1]
        else:
            print("[ERROR] Invalid category number!")
            input("Press Enter to continue...")
            return None
    except ValueError:
        print("[ERROR] Invalid input!")
        input("Press Enter to continue...")
        return None


def select_category_hierarchical(store, title="SELECT CATEGORY"):
    """
    Interactive hierarchical category selection for product operations.
    
    Args:
        store: Store instance
        title: Title to display
        
    Returns:
        str: Selected category path, or None if cancelled
    """
    current_path = ""
    
    while True:
        clear_screen()
        print_header()
        
        # Display title and breadcrumb
        print(f"\n {title}:")
        if current_path:
            breadcrumb = " > ".join(["Home"] + current_path.split('/'))
            print(f"Current Location: {breadcrumb}")
        else:
            print(f"Current Location: Home")
        
        # Get subcategories in current location
        subcategories = store.get_subcategories(current_path)
        
        print("\n[FOLDERS] Available Categories:")
        
        # Show option to select current category (if not at root)
        if current_path:
            print("0. [SELECT] Choose this category")
        
        # Display subcategories
        if subcategories:
            for i, subcat in enumerate(subcategories, 1):
                stats = store.get_category_stats(f"{current_path}/{subcat}" if current_path else subcat)
                total_products = stats['total_products'] if stats else 0
                print(f"{i:2d}. [FOLDER] {subcat} ({total_products} products)")
        
        if not subcategories and not current_path:
            print("No categories available. You need to create categories first.")
        
        print("\nNavigation Options:")
        if current_path:
            print("U - Go up one level")
        print("H - Go to Home")
        print("C - Cancel selection")
        print("-" * 40)
        
        choice = input("Select option: ").strip().lower()
        
        if choice == 'c':
            return None
        elif choice == 'h':
            current_path = ""
        elif choice == 'u' and current_path:
            path_parts = current_path.split('/')
            if len(path_parts) > 1:
                current_path = '/'.join(path_parts[:-1])
            else:
                current_path = ""
        elif choice == '0' and current_path:
            return current_path
        elif choice.isdigit():
            num = int(choice)
            if 1 <= num <= len(subcategories):
                selected_subcat = subcategories[num - 1]
                current_path = f"{current_path}/{selected_subcat}" if current_path else selected_subcat
            else:
                print("[ERROR] Invalid category number!")
                input("Press Enter to continue...")
        else:
            print("[ERROR] Invalid option!")
            input("Press Enter to continue...")


def statistics_menu(store):
    """Handle store statistics display."""
    clear_screen()
    print_header()
    print("\n STORE STATISTICS:")
    
    stats = store.get_store_stats()
    print(f"Total Products: {stats['total_products']}")
    print(f"Total Customers: {stats['total_customers']}")
    print(f"Pending Orders: {stats['pending_orders']}")
    print(f"Total Stock Value: ${stats['total_stock_value']:.2f}")
    
    print("\n Low Stock Alert:")
    low_stock = store.get_low_stock_products()
    if low_stock:
        for product in low_stock[:5]:  # Show top 5
            print(f"[!]  {product.name} - Stock: {product.stock}")
    else:
        print("[OK] All products have adequate stock.")
    
    input("\nPress Enter to continue...")


def data_menu(store):
    """Handle data management operations."""
    while True:
        clear_screen()
        print_header()
        print("\n DATA MANAGEMENT:")
        print("1. Save Store Data")
        print("2. Load Store Data")
        print("0. Back to Main Menu")
        print("-" * 40)
        
        choice = input("Select option: ").strip()
        
        if choice == "1":
            print("\n[SAVE] SAVE STORE DATA:")
            filename = input("Enter filename (default: store_data.json): ").strip()
            if not filename:
                filename = "store_data.json"
            
            # Show what will be saved
            stats = store.get_store_stats()
            print(f"\nData to save:")
            print(f"  - Products: {stats['total_products']}")
            print(f"  - Customers: {stats['total_customers']}")
            print(f"  - Pending Orders: {stats['pending_orders']}")
            print(f"  - File: {filename}")
            
            confirm = input(f"\nDo you want to save the current store data to '{filename}'? (y/N): ").strip().lower()
            if confirm == 'y':
                store.save_data(filename)
            else:
                print("[INFO] Data save cancelled.")
            input("Press Enter to continue...")
        
        elif choice == "2":
            print("\n[LOAD] LOAD STORE DATA:")
            filename = input("Enter filename (default: store_data.json): ").strip()
            if not filename:
                filename = "store_data.json"
            
            # Check if file exists and show current data status
            import os
            if os.path.exists(filename):
                print(f"\nFile '{filename}' found.")
            else:
                print(f"\nWARNING: File '{filename}' does not exist!")
            
            current_stats = store.get_store_stats()
            print(f"\nCurrent store data:")
            print(f"  - Products: {current_stats['total_products']}")
            print(f"  - Customers: {current_stats['total_customers']}")
            print(f"  - Pending Orders: {current_stats['pending_orders']}")
            
            print(f"\nWARNING: Loading will replace ALL current data!")
            confirm = input(f"\nDo you want to load data from '{filename}' and replace current store data? (y/N): ").strip().lower()
            if confirm == 'y':
                store.load_data(filename)
            else:
                print("[INFO] Data load cancelled.")
            input("Press Enter to continue...")
        
        elif choice == "0":
            break
        
        else:
            print("[ERROR] Invalid option!")
            input("Press Enter to continue...")


def handle_exit(store):
    """
    Handle program exit with save confirmation.
    
    Args:
        store: Store instance
        
    Returns:
        bool: True if should exit, False if should continue
    """
    clear_screen()
    print_header()
    
    print("\n[EXIT] PROGRAM EXIT:")
    
    # First confirmation - do you want to exit?
    exit_confirm = input("Do you want to exit the program? (y/N): ").strip().lower()
    if exit_confirm != 'y':
        print("[INFO] Exit cancelled. Returning to main menu.")
        input("Press Enter to continue...")
        return False
    
    # Ask about saving
    print("\nBefore exiting...")
    save_confirm = input("Do you want to save your data? (y/N): ").strip().lower()
    
    if save_confirm == 'y':
        # User wants to save
        print("\n[SAVE] SAVE BEFORE EXIT:")
        filename = input("Enter filename (default: store_data.json): ").strip()
        if not filename:
            filename = "store_data.json"
        
        # Show what will be saved
        stats = store.get_store_stats()
        print(f"\nData to save:")
        print(f"  - Products: {stats['total_products']}")
        print(f"  - Customers: {stats['total_customers']}")
        print(f"  - Pending Orders: {stats['pending_orders']}")
        print(f"  - File: {filename}")
        
        # Final save confirmation
        final_save_confirm = input(f"\nSave data to '{filename}' and exit? (y/N): ").strip().lower()
        if final_save_confirm == 'y':
            store.save_data(filename)
            print("\n Thank you for using Nadie se salva solo store system!")
            return True
        else:
            print("[INFO] Save cancelled.")
            # Ask again if they want to exit without saving
            no_save_confirm = input("Are you sure you want to exit WITHOUT saving? (y/N): ").strip().lower()
            if no_save_confirm == 'y':
                print("\n Thank you for using Nadie se salva solo store system!")
                print("Exiting without saving...")
                return True
            else:
                print("[INFO] Exit cancelled. Returning to main menu.")
                input("Press Enter to continue...")
                return False
    else:
        # User doesn't want to save
        print("\nYou chose not to save your data.")
        no_save_confirm = input("Are you sure you want to exit WITHOUT saving? (y/N): ").strip().lower()
        if no_save_confirm == 'y':
            print("\n Thank you for using Nadie se salva solo store system!")
            print("Exiting without saving...")
            return True
        else:
            print("[INFO] Exit cancelled. Returning to main menu.")
            input("Press Enter to continue...")
            return False


def handle_interrupt(store):
    """
    Handle keyboard interrupt (Ctrl+C) with save confirmation.
    
    Args:
        store: Store instance
        
    Returns:
        bool: True if should exit, False if should continue program
    """
    print("\n\n[INTERRUPT] Program interrupted (Ctrl+C)")
    print("Before closing the program...")
    
    try:
        # Ask about saving
        save_confirm = input("Do you want to save your data? (y/N): ").strip().lower()
        
        if save_confirm == 'y':
            # User wants to save
            filename = input("Enter filename (default: store_data.json): ").strip()
            if not filename:
                filename = "store_data.json"
            
            # Show what will be saved
            stats = store.get_store_stats()
            print(f"\nData to save:")
            print(f"  - Products: {stats['total_products']}")
            print(f"  - Customers: {stats['total_customers']}")
            print(f"  - Pending Orders: {stats['pending_orders']}")
            print(f"  - File: {filename}")
            
            # Final save confirmation
            final_save_confirm = input(f"\nSave data to '{filename}' and exit? (y/N): ").strip().lower()
            if final_save_confirm == 'y':
                store.save_data(filename)
                print("Data saved successfully!")
            else:
                print("Save cancelled.")
                # Ask again if they want to exit without saving
                no_save_confirm = input("Are you sure you want to exit WITHOUT saving? (y/N): ").strip().lower()
                if no_save_confirm != 'y':
                    print("Exit cancelled. Returning to main menu...")
                    return False
        else:
            # User doesn't want to save
            print("You chose not to save your data.")
            no_save_confirm = input("Are you sure you want to exit WITHOUT saving? (y/N): ").strip().lower()
            if no_save_confirm != 'y':
                print("Exit cancelled. Returning to main menu...")
                return False
        
        print("\n Thank you for using Nadie se salva solo store system!")
        print("Goodbye!")
        return True
        
    except KeyboardInterrupt:
        # If user presses Ctrl+C again during the save process, force quit
        print("\n\nForced exit. No data saved. Goodbye!")
        return True
    except EOFError:
        # Handle case where input is not available
        print("\nInput not available. Exiting without saving...")
        return True


def main():
    """Main program function."""
    store = Store()
    
    # Load initial data
    print("Loading store data...")
    store.load_data()
    
    while True:
        clear_screen()
        print_header()
        print_menu()
        
        choice = input("Select option: ").strip()
        
        if choice == "1":
            product_menu(store)
        elif choice == "2":
            customer_menu(store)
        elif choice == "3":
            order_menu(store)
        elif choice == "4":
            recently_viewed_menu(store)
        elif choice == "5":
            category_menu(store)
        elif choice == "6":
            statistics_menu(store)
        elif choice == "7":
            data_menu(store)
        elif choice == "0":
            if handle_exit(store):
                sys.exit(0)
        else:
            print("[ERROR] Invalid option! Please try again.")
            input("Press Enter to continue...")


if __name__ == "__main__":
    # Main program loop that can restart after cancelled interrupts
    while True:
        try:
            main()
            break  # Normal exit from main menu
        except KeyboardInterrupt:
            # Create a minimal store instance for interrupt handling
            # Since the interrupt can happen anywhere, we'll try to access the store from main
            # For now, create a new store and inform the user about potential data loss
            store = Store()
            store.load_data()  # Load current data
            should_exit = handle_interrupt(store)
            if should_exit:
                sys.exit(0)
            # If should_exit is False, continue the loop to restart main()
            print("Returning to main menu...")
            input("Press Enter to continue...")
        except Exception as e:
            print(f"\n[ERROR] An error occurred: {e}")
            input("Press Enter to exit...")
            sys.exit(1)
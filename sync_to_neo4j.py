import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from delivery_app.models import User, Product, Category, Order, OrderItem
from delivery_app.neo4j_db import neo4j_db

def sync_mongodb_to_neo4j():
    """
    Sync all data from MongoDB to Neo4j graph database.
    Creates nodes for users, products, categories and relationships for purchases.
    """
    
    print("=" * 60)
    print("SYNCING MONGODB DATA TO NEO4J")
    print("=" * 60)
    
    # Connect to Neo4j
    if not neo4j_db.connect():
        print("Failed to connect to Neo4j. Please ensure Neo4j is running.")
        print("\nTo start Neo4j:")
        print("  1. Install Neo4j Desktop or Docker")
        print("  2. Start Neo4j service")
        print("  3. Update .env with correct credentials")
        return
    
    try:
        # Clear existing data (optional - comment out if you want to keep existing data)
        print("\n[1/5] Clearing existing Neo4j data...")
        neo4j_db.clear_all_data()
        
        # Sync Categories
        print("\n[2/5] Syncing categories...")
        categories = Category.objects.all()
        for cat in categories:
            neo4j_db.create_category_node(cat.name)
            print(f"  ✓ Category: {cat.name}")
        print(f"  Total: {categories.count()} categories")
        
        # Sync Products
        print("\n[3/5] Syncing products...")
        products = Product.objects.all()
        for product in products:
            neo4j_db.create_product_node(
                product_id=str(product.id),
                name=product.name,
                category=str(product.category) if product.category else "Uncategorized",
                price=float(product.price)
            )
            
            # Link product to category
            if product.category:
                neo4j_db.link_product_to_category(
                    product_id=str(product.id),
                    category_name=product.category.name
                )
            
            print(f"  ✓ Product: {product.name} ({product.category})")
        print(f"  Total: {products.count()} products")
        
        # Sync Users
        print("\n[4/5] Syncing users...")
        users = User.objects.all()
        for user in users:
            neo4j_db.create_user_node(
                user_id=str(user.id),
                username=user.username,
                email=user.email or ""
            )
            print(f"  ✓ User: {user.username}")
        print(f"  Total: {users.count()} users")
        
        # Sync Orders (create PURCHASED relationships)
        print("\n[5/5] Syncing orders and creating purchase relationships...")
        orders = Order.objects.all()
        purchase_count = 0
        for order in orders:
            order_items = OrderItem.objects.filter(order=order)
            for item in order_items:
                neo4j_db.create_purchase_relationship(
                    user_id=str(order.user.id),
                    product_id=str(item.product.id),
                    quantity=item.quantity,
                    price=float(item.price)
                )
                purchase_count += 1
                print(f"  ✓ {order.user.username} purchased {item.product.name} (x{item.quantity})")
        print(f"  Total: {purchase_count} purchase relationships")
        
        print("\n" + "=" * 60)
        print("✓ SYNC COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        print(f"\nGraph Database Summary:")
        print(f"  - {categories.count()} category nodes")
        print(f"  - {products.count()} product nodes")
        print(f"  - {users.count()} user nodes")
        print(f"  - {purchase_count} purchase relationships")
        print("\nYou can now use Neo4j for:")
        print("  • Product recommendations")
        print("  • User behavior analysis")
        print("  • Purchase pattern detection")
        print("  • Category-based suggestions")
        
    except Exception as e:
        print(f"\n✗ Error during sync: {e}")
        import traceback
        traceback.print_exc()
    finally:
        neo4j_db.close()

if __name__ == "__main__":
    sync_mongodb_to_neo4j()

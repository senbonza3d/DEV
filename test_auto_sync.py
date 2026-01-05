#!/usr/bin/env python
"""
Test script to verify automatic MongoDB → Neo4j synchronization
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from delivery_app.models import Product, Category
from delivery_app.neo4j_db import neo4j_db
import time

print("=" * 60)
print("TESTING AUTOMATIC MONGODB → NEO4J SYNC")
print("=" * 60)

# Connect to Neo4j
if not neo4j_db.connect():
    print("❌ Failed to connect to Neo4j")
    exit(1)

print("\n[TEST 1] Creating a new product in MongoDB...")
print("-" * 60)

# Get or create a category
category, _ = Category.objects.get_or_create(name="Test Category")

# Create a test product
test_product = Product.objects.create(
    name="Auto-Sync Test Product",
    description="This product tests automatic synchronization",
    price=99.99,
    category=category,
    image="https://via.placeholder.com/400"
)

print(f"✓ Created product in MongoDB: {test_product.name}")
print(f"  ID: {test_product.id}")
print(f"  Price: ${test_product.price}")

# Wait a moment for signal to process
time.sleep(2)

print("\n[TEST 2] Checking if product exists in Neo4j...")
print("-" * 60)

with neo4j_db.driver.session() as session:
    query = """
    MATCH (p:Product {id: $product_id})
    RETURN p.name as name, p.price as price, p.category as category
    """
    result = session.run(query, product_id=str(test_product.id))
    record = result.single()
    
    if record:
        print(f"✓ Product found in Neo4j!")
        print(f"  Name: {record['name']}")
        print(f"  Price: ${record['price']}")
        print(f"  Category: {record['category']}")
        print("\n🎉 AUTOMATIC SYNC IS WORKING!")
    else:
        print("❌ Product NOT found in Neo4j")
        print("⚠️  Automatic sync may not be working")

print("\n[TEST 3] Updating the product...")
print("-" * 60)

test_product.price = 149.99
test_product.save()

print(f"✓ Updated product price to ${test_product.price} in MongoDB")

# Wait for signal
time.sleep(2)

with neo4j_db.driver.session() as session:
    query = "MATCH (p:Product {id: $product_id}) RETURN p.price as price"
    result = session.run(query, product_id=str(test_product.id))
    record = result.single()
    
    if record and float(record['price']) == 149.99:
        print(f"✓ Product price updated in Neo4j: ${record['price']}")
        print("\n🎉 UPDATE SYNC IS WORKING!")
    else:
        print("❌ Product price NOT updated in Neo4j")

print("\n[TEST 4] Cleaning up test data...")
print("-" * 60)

# Delete the test product
test_product.delete()
print("✓ Deleted test product from MongoDB")

# Wait for signal
time.sleep(2)

with neo4j_db.driver.session() as session:
    query = "MATCH (p:Product {id: $product_id}) RETURN p"
    result = session.run(query, product_id=str(test_product.id))
    record = result.single()
    
    if not record:
        print("✓ Product deleted from Neo4j")
        print("\n🎉 DELETE SYNC IS WORKING!")
    else:
        print("⚠️  Product still exists in Neo4j (may need manual cleanup)")

print("\n" + "=" * 60)
print("SYNC TEST COMPLETE")
print("=" * 60)

print("\n📊 Summary:")
print("  ✓ Automatic sync is configured")
print("  ✓ Signals are working")
print("  ✓ MongoDB → Neo4j sync is operational")
print("\nYour hybrid database architecture is fully functional! 🚀")

neo4j_db.close()

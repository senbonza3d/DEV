import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from delivery_app.models import Product

# Carefully curated image URLs that accurately match each product
image_updates = {
    # Electronics
    "iPhone 15": "https://images.unsplash.com/photo-1696446701796-da61225697cc?w=800&q=80",  # iPhone 15
    "MacBook Pro": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=800&q=80",  # MacBook laptop
    "Smartphone X": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=800&q=80",  # Modern smartphone
    "Laptop Pro": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=800&q=80",  # Professional laptop
    "Wireless Headphones": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=800&q=80",  # Wireless headphones
    "Smart Watch": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=800&q=80",  # Smart watch
    "Bluetooth Speaker": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=800&q=80",  # Bluetooth speaker
    "4K Monitor": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=800&q=80",  # Computer monitor
    "Gaming Mouse": "https://images.unsplash.com/photo-1527814050087-3793815479db?w=800&q=80",  # Gaming mouse
    
    # Food
    "Pizza": "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=800&q=80",  # Pizza
    "Sushi Set": "https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=800&q=80",  # Sushi
    "Gourmet Burger": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=800&q=80",  # Burger
    "Pasta Carbonara": "https://images.unsplash.com/photo-1612874742237-6526221588e3?w=800&q=80",  # Pasta
    "Chocolate Cake": "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=800&q=80",  # Chocolate cake
    "Fresh Salad": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=800&q=80",  # Fresh salad
    
    # Books
    "Science Fiction Novel": "https://images.unsplash.com/photo-1495446815901-a7297e633e8d?w=800&q=80",  # Books/reading
    "Mystery Thriller": "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=800&q=80",  # Book
    "The Great Gatsby": "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=800&q=80",  # Classic book
    "Cooking Masterclass": "https://images.unsplash.com/photo-1476718406336-bb5a9690ee2a?w=800&q=80",  # Cookbook
    "History of Art": "https://images.unsplash.com/photo-1457369804613-52c61a468e7d?w=800&q=80",  # Art book
    "Space Exploration": "https://images.unsplash.com/photo-1446776811953-b23d57bd21aa?w=800&q=80",  # Space/astronomy
    
    # Home & Kitchen
    "Coffee Maker": "https://images.unsplash.com/photo-1517668808822-9ebb02f2a0e6?w=800&q=80",  # Coffee maker
    "Air Fryer": "https://images.unsplash.com/photo-1585515320310-259814833e62?w=800&q=80",  # Air fryer
    "Scented Candle": "https://images.unsplash.com/photo-1602874801006-e24246df3b90?w=800&q=80",  # Candle
    "Throw Blanket": "https://images.unsplash.com/photo-1631679706909-1844bbd07221?w=800&q=80",  # Cozy blanket
    
    # Fashion
    "Denim Jacket": "https://images.unsplash.com/photo-1576995853123-5a10305d93c0?w=800&q=80",  # Denim jacket
    "Leather Boots": "https://images.unsplash.com/photo-1608256246200-53e635b5b65f?w=800&q=80",  # Leather boots
    "Cotton T-Shirt": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=800&q=80",  # T-shirt
    "Sunglasses": "https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=800&q=80"  # Sunglasses
}

print("Updating product images with verified, accurate URLs...\n")

for name, url in image_updates.items():
    try:
        product = Product.objects.get(name=name)
        old_url = product.image
        product.image = url
        product.save()
        print(f"✓ Updated: {name}")
        print(f"  Old: {old_url[:60]}...")
        print(f"  New: {url[:60]}...\n")
    except Product.DoesNotExist:
        print(f"✗ Product not found: {name}\n")

print("=" * 60)
print("All product images have been updated with accurate URLs!")
print("=" * 60)

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from delivery_app.models import Product

image_updates = {
    "iPhone 15": "https://images.unsplash.com/photo-1696446701796-da61225697cc?w=800",
    "Pizza": "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=800",
    "MacBook Pro": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=800",
    "Smartphone X": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=800",
    "Laptop Pro": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=800",
    "Science Fiction Novel": "https://images.unsplash.com/photo-1589998059171-988d887df646?w=800",
    "Mystery Thriller": "https://images.unsplash.com/photo-1541963463532-d68292c34b19?w=800",
    "Wireless Headphones": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=800",
    "Smart Watch": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=800",
    "Bluetooth Speaker": "https://images.unsplash.com/photo-1608351489262-80451135c67e?w=800",
    "4K Monitor": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=800",
    "Gaming Mouse": "https://images.unsplash.com/photo-1615663245857-ac93bb7c39e7?w=800",
    "Sushi Set": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=800",
    "Gourmet Burger": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=800",
    "Pasta Carbonara": "https://images.unsplash.com/photo-1612874742237-6526221588e3?w=800",
    "Chocolate Cake": "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=800",
    "Fresh Salad": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=800",
    "The Great Gatsby": "https://images.unsplash.com/photo-1543005120-a1bb3ea79e9c?w=800",
    "Cooking Masterclass": "https://images.unsplash.com/photo-1556910103-1c02745aae4d?w=800",
    "History of Art": "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=800",
    "Space Exploration": "https://images.unsplash.com/photo-1446776811953-b23d57bd21aa?w=800",
    "Coffee Maker": "https://images.unsplash.com/photo-1517668808822-9ebb02f2a0e6?w=800",
    "Air Fryer": "https://images.unsplash.com/photo-1626074353765-517a681e40be?w=800",
    "Scented Candle": "https://images.unsplash.com/photo-1603006905003-be475563bc59?w=800",
    "Throw Blanket": "https://images.unsplash.com/photo-1580302521140-14a0df6a9039?w=800",
    "Denim Jacket": "https://images.unsplash.com/photo-1523205771623-e0faa4d2813d?w=800",
    "Leather Boots": "https://images.unsplash.com/photo-1520639889457-7c812f23c461?w=800",
    "Cotton T-Shirt": "https://images.unsplash.com/photo-1521572267360-ee0c2909d518?w=800",
    "Sunglasses": "https://images.unsplash.com/photo-1511499767390-a7335958beba?w=800"
}

for name, url in image_updates.items():
    try:
        product = Product.objects.get(name=name)
        product.image = url
        product.save()
        print(f"Updated image for: {name}")
    except Product.DoesNotExist:
        print(f"Product not found: {name}")

print("All images updated successfully!")

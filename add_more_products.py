import os
import django
import random

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from delivery_app.models import Category, Product

def add_products():
    # Define categories and their products
    data = {
        "Electronics": [
            ("Wireless Headphones", "High-quality noise-canceling headphones.", 199.99, "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500"),
            ("Smart Watch", "Track your fitness and stay connected.", 249.50, "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500"),
            ("Bluetooth Speaker", "Portable speaker with deep bass.", 79.99, "https://images.unsplash.com/photo-1608351489262-80451135c67e?w=500"),
            ("4K Monitor", "Stunning 27-inch display for work and play.", 349.00, "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=500"),
            ("Gaming Mouse", "Precision mouse with RGB lighting.", 59.99, "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?w=500"),
        ],
        "Food": [
            ("Sushi Set", "Fresh assortment of nigiri and rolls.", 25.00, "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=500"),
            ("Gourmet Burger", "Juicy beef patty with premium toppings.", 15.99, "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=500"),
            ("Pasta Carbonara", "Classic Italian pasta with creamy sauce.", 14.50, "https://images.unsplash.com/photo-1612874742237-6526221588e3?w=500"),
            ("Chocolate Cake", "Rich and moist triple chocolate cake.", 8.99, "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=500"),
            ("Fresh Salad", "Healthy mix of greens and vegetables.", 11.00, "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=500"),
        ],
        "Books": [
            ("The Great Gatsby", "A classic novel about the American Dream.", 10.99, "https://images.unsplash.com/photo-1543005120-a1bb3ea79e9c?w=500"),
            ("Cooking Masterclass", "Learn to cook like a professional chef.", 29.99, "https://images.unsplash.com/photo-1556910103-1c02745aae4d?w=500"),
            ("History of Art", "A comprehensive guide to art through the ages.", 45.00, "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=500"),
            ("Space Exploration", "Journey through the stars and beyond.", 19.95, "https://images.unsplash.com/photo-1446776811953-b23d57bd21aa?w=500"),
        ],
        "Home & Kitchen": [
            ("Coffee Maker", "Brew the perfect cup of coffee every morning.", 89.99, "https://images.unsplash.com/photo-1517668808822-9ebb02f2a0e6?w=500"),
            ("Air Fryer", "Healthy cooking with little to no oil.", 129.00, "https://images.unsplash.com/photo-1626074353765-517a681e40be?w=500"),
            ("Scented Candle", "Relaxing lavender scent for your home.", 15.00, "https://images.unsplash.com/photo-1603006905003-be475563bc59?w=500"),
            ("Throw Blanket", "Soft and cozy blanket for your sofa.", 35.00, "https://images.unsplash.com/photo-1580302521140-14a0df6a9039?w=500"),
        ],
        "Fashion": [
            ("Denim Jacket", "Classic style for any season.", 65.00, "https://images.unsplash.com/photo-1523205771623-e0faa4d2813d?w=500"),
            ("Leather Boots", "Durable and stylish leather boots.", 120.00, "https://images.unsplash.com/photo-1520639889457-7c812f23c461?w=500"),
            ("Cotton T-Shirt", "Comfortable everyday essential.", 19.99, "https://images.unsplash.com/photo-1521572267360-ee0c2909d518?w=500"),
            ("Sunglasses", "UV protection with a modern look.", 49.00, "https://images.unsplash.com/photo-1511499767390-a7335958beba?w=500"),
        ]
    }

    for cat_name, products in data.items():
        category, created = Category.objects.get_or_create(name=cat_name)
        if created:
            print(f"Created category: {cat_name}")
        
        for name, desc, price, img in products:
            product, p_created = Product.objects.get_or_create(
                name=name,
                defaults={
                    'description': desc,
                    'price': price,
                    'image': img,
                    'category': category
                }
            )
            if p_created:
                print(f"Added product: {name}")
            else:
                print(f"Product already exists: {name}")

if __name__ == "__main__":
    add_products()
    print("Done adding products!")

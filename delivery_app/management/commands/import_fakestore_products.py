import requests
from django.core.management.base import BaseCommand
from delivery_app.models import Product, Category

class Command(BaseCommand):
    help = 'Import products from Fake Store API'

    def handle(self, *args, **kwargs):
        url = 'https://fakestoreapi.com/products'
        response = requests.get(url)
        products = response.json()

        for item in products:
            # Create or get category
            category_name = item.get('category', 'Uncategorized')
            category, _ = Category.objects.get_or_create(name=category_name)

            # Create product
            Product.objects.create(
                name=item['title'],
                description=item['description'],
                price=item['price'],
                image=item['image'],
                category=category
            )
        self.stdout.write(self.style.SUCCESS('Imported products from Fake Store API!')) 
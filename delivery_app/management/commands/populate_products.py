from django.core.management.base import BaseCommand, CommandError
from delivery_app.models import Category, Product

class Command(BaseCommand):
    help = 'Populates the database with sample products and categories.'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Creating sample data...'))

        # Create categories
        category1, created = Category.objects.get_or_create(name='Electronics', defaults={'description': 'Electronic gadgets and devices'})
        category2, created = Category.objects.get_or_create(name='Books', defaults={'description': 'Books of various genres'})

        # Create products
        products_to_create = [
            {
                'name': 'Smartphone X',
                'description': 'Latest model with advanced features.',
                'price': '699.99',
                'image': 'https://picsum.photos/seed/smartphone/400/400',
                'category': category1,
            },
            {
                'name': 'Laptop Pro',
                'description': 'Powerful laptop for professionals.',
                'price': '1200.00',
                'image': 'https://picsum.photos/seed/laptop/400/400',
                'category': category1,
            },
            {
                'name': 'Science Fiction Novel',
                'description': 'An exciting sci-fi adventure.',
                'price': '15.50',
                'image': 'https://picsum.photos/seed/scifi/400/400',
                'category': category2,
            },
             {
                'name': 'Mystery Thriller',
                'description': 'A gripping mystery novel.',
                'price': '12.99',
                'image': 'https://picsum.photos/seed/mystery/400/400',
                'category': category2,
            },
        ]

        for product_data in products_to_create:
            product, created = Product.objects.get_or_create(name=product_data['name'], defaults=product_data)
            if created:
                self.stdout.write(self.style.SUCCESS(f'Successfully created product: {product.name}'))
            else:
                 self.stdout.write(self.style.WARNING(f'Product already exists: {product.name}'))

        self.stdout.write(self.style.SUCCESS('Sample data creation finished.')) 
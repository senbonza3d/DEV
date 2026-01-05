import os
import django
import json

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from delivery_app.models import Product

products = Product.objects.all()
data = []
for p in products:
    data.append({
        'id': str(p.id),
        'name': p.name,
        'category': str(p.category),
        'current_image': p.image
    })

print(json.dumps(data, indent=2))

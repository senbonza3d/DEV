import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from django.db.models import Count, Max
from delivery_app.models import Comment

print("Starting duplicate comment cleanup...")

# Find duplicate comments (more than one comment per product and user)
duplicates = Comment.objects.values('product', 'user').annotate(count=Count('id'), max_id=Max('id')).filter(count__gt=1)

print(f"Found {duplicates.count()} sets of duplicate comments.")

# Delete duplicate comments, keeping the most recent one
for duplicate in duplicates:
    # Get comments for this product and user, exclude the most recent one
    comments_to_delete = Comment.objects.filter(
        product=duplicate['product'],
        user=duplicate['user']
    ).exclude(id=duplicate['max_id'])

    deleted_count, _ = comments_to_delete.delete()
    print(f"Deleted {deleted_count} duplicate comments for product {duplicate['product']} and user {duplicate['user']}.")

print("Finished cleaning duplicate comments.")

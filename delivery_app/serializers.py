from rest_framework import serializers
from .models import Category, Product, Comment, Rating, OrderItem, Order, User

class UserSerializer(serializers.ModelSerializer):
    id = serializers.CharField(read_only=True)
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'password')

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''), # Email is optional
            password=validated_data['password']
        )
        return user

class CategorySerializer(serializers.ModelSerializer):
    id = serializers.CharField(read_only=True)
    class Meta:
        model = Category
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    id = serializers.CharField(read_only=True)
    category = serializers.StringRelatedField()

    class Meta:
        model = Product
        fields = ('id', 'name', 'description', 'price', 'image', 'category', 'created_at', 'updated_at')

class CommentSerializer(serializers.ModelSerializer):
    id = serializers.CharField(read_only=True)
    product = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all())
    user = serializers.ReadOnlyField(source='user.username') # Display username

    class Meta:
        model = Comment
        fields = ('id', 'product', 'user', 'text', 'created_at')
        read_only_fields = ('user', 'created_at') # User and timestamp are set by backend

    def to_representation(self, instance):
        ret = super().to_representation(instance)
        if 'product' in ret and ret['product'] is not None:
            ret['product'] = str(ret['product'])
        return ret

class RatingSerializer(serializers.ModelSerializer):
    id = serializers.CharField(read_only=True)
    product = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all())
    user = serializers.ReadOnlyField(source='user.username') # Display username

    class Meta:
        model = Rating
        fields = ('id', 'product', 'user', 'rating', 'created_at')
        read_only_fields = ('user', 'created_at') # User and timestamp are set by backend

    def to_representation(self, instance):
        ret = super().to_representation(instance)
        if 'product' in ret and ret['product'] is not None:
            ret['product'] = str(ret['product'])
        return ret

class OrderItemSerializer(serializers.ModelSerializer):
    id = serializers.CharField(read_only=True)
    # We might want to include product details for display
    product = ProductSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all(), source='product', write_only=True)

    class Meta:
        model = OrderItem
        fields = ('id', 'product', 'product_id', 'quantity', 'price')
        read_only_fields = ('product', 'price') # Product details and price at order time are set by backend

    def to_representation(self, instance):
        ret = super().to_representation(instance)
        # product is already handled by ProductSerializer, but if there were other FKs...
        return ret

class OrderSerializer(serializers.ModelSerializer):
    id = serializers.CharField(read_only=True)
    items = OrderItemSerializer(many=True, read_only=True) # Nested serializer for order items
    delivery_address = serializers.CharField(write_only=True)
    # Add a write-only field for cart items to process on creation
    cart_items = serializers.JSONField(write_only=True)

    class Meta:
        model = Order
        fields = (
            'id', 'user', 'created_at', 'updated_at', 'is_delivered', 
            'first_name', 'last_name', 'email', 'phone', 
            'delivery_address', 'city', 'state', 'zip_code', 'country', 
            'payment_method', 'notes', 'total_price', 'items', 'cart_items'
        )
        read_only_fields = ('user', 'created_at', 'updated_at', 'is_delivered', 'total_price') # These are set by backend

    def create(self, validated_data):
        cart_items_data = validated_data.pop('cart_items')
        # delivery_address is now a regular field in validated_data, no need to pop it unless we want to handle it specially
        # But for consistency with how it's sent from frontend, let's keep it simple.

        # Calculate total price based on cart items
        total_price = 0
        order_items = []
        for item_data in cart_items_data:
            try:
                product = Product.objects.get(id=item_data['id'])
                quantity = item_data['quantity']
                # Use the current price of the product for the order item
                item_price = product.price * quantity
                total_price += item_price
                order_items.append({'product': product, 'quantity': quantity, 'price': product.price})
            except Product.DoesNotExist:
                # Handle case where product in cart doesn't exist (e.g., show error or skip)
                continue # Skipping for now, but in a real app, you'd handle this more robustly

        order = Order.objects.create(user=self.context['request'].user, total_price=total_price, **validated_data)

        # Create OrderItem instances
        for item_data in order_items:
            OrderItem.objects.create(order=order, **item_data)

        return order

    def to_representation(self, instance):
        ret = super().to_representation(instance)
        if 'user' in ret and ret['user'] is not None:
            ret['user'] = str(ret['user'])
        return ret 
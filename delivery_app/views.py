from django.shortcuts import render
from rest_framework import viewsets, generics
from rest_framework.response import Response
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token
from rest_framework.settings import api_settings
from .models import Category, Product, Comment, Rating, Order
from .serializers import CategorySerializer, ProductSerializer, UserSerializer, CommentSerializer, RatingSerializer, OrderSerializer
from rest_framework.permissions import IsAdminUser, IsAuthenticated

# Create your views here.

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    lookup_value_regex = '[0-9a-fA-F]{24}'

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_value_regex = '[0-9a-fA-F]{24}'

# View for user registration
class RegisterView(generics.CreateAPIView):
    serializer_class = UserSerializer

class CustomAuthToken(ObtainAuthToken):
    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'is_superuser': user.is_superuser,
            'username': user.username,
        })

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all().order_by('-created_at') # Order by newest first
    serializer_class = CommentSerializer
    lookup_value_regex = '[0-9a-fA-F]{24}'

    def perform_create(self, serializer):
        # Set the user of the comment to the currently logged-in user
        serializer.save(user=self.request.user)

    def get_queryset(self):
        # Filter comments by product if product_id is provided in the URL
        queryset = Comment.objects.all().order_by('-created_at')
        product_id = self.request.query_params.get('product_id', None)
        if product_id is not None:
            queryset = queryset.filter(product__id=product_id)
        return queryset

class RatingViewSet(viewsets.ModelViewSet):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer
    lookup_value_regex = '[0-9a-fA-F]{24}'

    def perform_create(self, serializer):
        # Set the user of the rating to the currently logged-in user
        serializer.save(user=self.request.user)

    def get_queryset(self):
        # Filter ratings by product if product_id is provided in the URL
        queryset = Rating.objects.all()
        product_id = self.request.query_params.get('product_id', None)
        if product_id is not None:
            queryset = queryset.filter(product__id=product_id)
        return queryset

class OrderCreateView(generics.CreateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = OrderSerializer

    def perform_create(self, serializer):
        # The serializer's create method handles OrderItem creation and total price calculation
        serializer.save()

class OrderViewSet(viewsets.ReadOnlyModelViewSet):
    # Use ReadOnlyModelViewSet as we only need list and retrieve
    serializer_class = OrderSerializer
    lookup_value_regex = '[0-9a-fA-F]{24}'
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser:
            queryset = Order.objects.all().order_by('-created_at')
            user_id = self.request.query_params.get('user_id', None)
            if user_id is not None:
                queryset = queryset.filter(user__id=user_id)
            return queryset
        # Regular users only see their own orders
        return Order.objects.filter(user=user).order_by('-created_at')

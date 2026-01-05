from django.urls import path, include # Import path and include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import ObtainAuthToken # Import ObtainAuthToken
from .views import CategoryViewSet, ProductViewSet, RegisterView, CustomAuthToken, CommentViewSet, RatingViewSet, OrderCreateView, OrderViewSet # Import OrderViewSet
from .neo4j_views import ProductRecommendationsView, PopularProductsView, UserPurchaseHistoryView

router = DefaultRouter()
router.register('categories', CategoryViewSet)
router.register('products', ProductViewSet)
router.register('comments', CommentViewSet) # Register CommentViewSet
router.register('ratings', RatingViewSet) # Register RatingViewSet
router.register('admin/orders', OrderViewSet, basename='admin-orders') # Register OrderViewSet with a specific base name

# Add authentication URLs
urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomAuthToken.as_view(), name='login'),
    path('orders/', OrderCreateView.as_view(), name='order-list-create'), # Add URL for creating orders
    # Neo4j-powered endpoints
    path('recommendations/', ProductRecommendationsView.as_view(), name='recommendations'),
    path('popular/', PopularProductsView.as_view(), name='popular-products'),
    path('my-purchases/', UserPurchaseHistoryView.as_view(), name='my-purchases'),
]

urlpatterns += router.urls # Include router URLs 
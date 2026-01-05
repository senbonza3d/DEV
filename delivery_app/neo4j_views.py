from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .neo4j_db import neo4j_db
from .models import Product
from .serializers import ProductSerializer

class ProductRecommendationsView(APIView):
    """
    API endpoint to get personalized product recommendations using Neo4j graph database.
    
    GET /api/recommendations/
    Returns recommended products based on:
    - User's purchase history
    - Similar users' purchases
    - Category preferences
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        user_id = str(request.user.id)
        
        try:
            # Connect to Neo4j
            if not neo4j_db.driver:
                neo4j_db.connect()
            
            # Get recommendations from Neo4j
            collaborative_recs = neo4j_db.get_product_recommendations(user_id, limit=5)
            category_recs = neo4j_db.get_category_recommendations(user_id, limit=5)
            
            # Combine and deduplicate recommendations
            all_recs = collaborative_recs + category_recs
            seen_ids = set()
            unique_recs = []
            
            for rec in all_recs:
                if rec['product_id'] not in seen_ids:
                    seen_ids.add(rec['product_id'])
                    unique_recs.append(rec)
            
            # Limit to top 10
            unique_recs = unique_recs[:10]
            
            # Fetch full product details from MongoDB
            product_ids = [rec['product_id'] for rec in unique_recs]
            products = Product.objects.filter(id__in=product_ids)
            
            # Serialize products
            serializer = ProductSerializer(products, many=True)
            
            return Response({
                'count': len(serializer.data),
                'recommendations': serializer.data,
                'algorithm': 'collaborative_filtering_and_category_based'
            })
            
        except Exception as e:
            return Response({
                'error': 'Failed to get recommendations',
                'detail': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class PopularProductsView(APIView):
    """
    API endpoint to get popular products based on Neo4j purchase data.
    
    GET /api/popular/
    Returns most purchased products across all users.
    """
    
    def get(self, request):
        try:
            # Connect to Neo4j
            if not neo4j_db.driver:
                neo4j_db.connect()
            
            # Get popular products from Neo4j
            popular = neo4j_db.get_popular_products(limit=10)
            
            # Fetch full product details from MongoDB
            product_ids = [p['product_id'] for p in popular]
            products = Product.objects.filter(id__in=product_ids)
            
            # Create a map for ordering
            product_map = {str(p.id): p for p in products}
            ordered_products = [product_map[pid] for pid in product_ids if pid in product_map]
            
            # Serialize products
            serializer = ProductSerializer(ordered_products, many=True)
            
            return Response({
                'count': len(serializer.data),
                'popular_products': serializer.data
            })
            
        except Exception as e:
            return Response({
                'error': 'Failed to get popular products',
                'detail': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class UserPurchaseHistoryView(APIView):
    """
    API endpoint to get user's purchase history from Neo4j.
    
    GET /api/my-purchases/
    Returns all products purchased by the authenticated user.
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        user_id = str(request.user.id)
        
        try:
            # Connect to Neo4j
            if not neo4j_db.driver:
                neo4j_db.connect()
            
            # Get purchase history from Neo4j
            purchases = neo4j_db.get_user_purchase_history(user_id)
            
            return Response({
                'count': len(purchases),
                'purchases': purchases
            })
            
        except Exception as e:
            return Response({
                'error': 'Failed to get purchase history',
                'detail': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

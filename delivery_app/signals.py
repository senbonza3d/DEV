from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import User, Product, Order, OrderItem, Category
from .neo4j_db import neo4j_db
import logging

logger = logging.getLogger(__name__)

# Ensure Neo4j connection
def ensure_neo4j_connection():
    """Ensure Neo4j is connected before operations"""
    if not neo4j_db.driver:
        try:
            neo4j_db.connect()
        except Exception as e:
            logger.error(f"Failed to connect to Neo4j: {e}")
            return False
    return True


@receiver(post_save, sender=User)
def sync_user_to_neo4j(sender, instance, created, **kwargs):
    """Automatically sync user to Neo4j when created or updated"""
    if not ensure_neo4j_connection():
        return
    
    try:
        neo4j_db.create_user_node(
            user_id=str(instance.id),
            username=instance.username,
            email=instance.email or ""
        )
        if created:
            logger.info(f"✓ Synced new user to Neo4j: {instance.username}")
        else:
            logger.info(f"✓ Updated user in Neo4j: {instance.username}")
    except Exception as e:
        logger.error(f"Failed to sync user to Neo4j: {e}")


@receiver(post_save, sender=Category)
def sync_category_to_neo4j(sender, instance, created, **kwargs):
    """Automatically sync category to Neo4j when created or updated"""
    if not ensure_neo4j_connection():
        return
    
    try:
        neo4j_db.create_category_node(instance.name)
        if created:
            logger.info(f"✓ Synced new category to Neo4j: {instance.name}")
    except Exception as e:
        logger.error(f"Failed to sync category to Neo4j: {e}")


@receiver(post_save, sender=Product)
def sync_product_to_neo4j(sender, instance, created, **kwargs):
    """Automatically sync product to Neo4j when created or updated"""
    if not ensure_neo4j_connection():
        return
    
    try:
        neo4j_db.create_product_node(
            product_id=str(instance.id),
            name=instance.name,
            category=str(instance.category) if instance.category else "Uncategorized",
            price=float(instance.price)
        )
        
        # Link to category
        if instance.category:
            neo4j_db.link_product_to_category(
                product_id=str(instance.id),
                category_name=instance.category.name
            )
        
        if created:
            logger.info(f"✓ Synced new product to Neo4j: {instance.name}")
        else:
            logger.info(f"✓ Updated product in Neo4j: {instance.name}")
    except Exception as e:
        logger.error(f"Failed to sync product to Neo4j: {e}")


@receiver(post_save, sender=Order)
def sync_order_to_neo4j(sender, instance, created, **kwargs):
    """Automatically sync order to Neo4j when created"""
    if not created:  # Only sync new orders
        return
    
    if not ensure_neo4j_connection():
        return
    
    try:
        # Get all order items for this order
        order_items = OrderItem.objects.filter(order=instance)
        
        for item in order_items:
            # Create purchase relationship
            neo4j_db.create_purchase_relationship(
                user_id=str(instance.user.id),
                product_id=str(item.product.id),
                quantity=item.quantity,
                price=float(item.price)
            )
            logger.info(f"✓ Synced purchase to Neo4j: {instance.user.username} -> {item.product.name}")
    except Exception as e:
        logger.error(f"Failed to sync order to Neo4j: {e}")


@receiver(post_delete, sender=Product)
def delete_product_from_neo4j(sender, instance, **kwargs):
    """Remove product from Neo4j when deleted from MongoDB"""
    if not ensure_neo4j_connection():
        return
    
    try:
        with neo4j_db.driver.session() as session:
            query = """
            MATCH (p:Product {id: $product_id})
            DETACH DELETE p
            """
            session.run(query, product_id=str(instance.id))
            logger.info(f"✓ Deleted product from Neo4j: {instance.name}")
    except Exception as e:
        logger.error(f"Failed to delete product from Neo4j: {e}")


@receiver(post_delete, sender=User)
def delete_user_from_neo4j(sender, instance, **kwargs):
    """Remove user from Neo4j when deleted from MongoDB"""
    if not ensure_neo4j_connection():
        return
    
    try:
        with neo4j_db.driver.session() as session:
            query = """
            MATCH (u:User {id: $user_id})
            DETACH DELETE u
            """
            session.run(query, user_id=str(instance.id))
            logger.info(f"✓ Deleted user from Neo4j: {instance.username}")
    except Exception as e:
        logger.error(f"Failed to delete user from Neo4j: {e}")

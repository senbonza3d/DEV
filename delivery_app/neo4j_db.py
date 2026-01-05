from neo4j import GraphDatabase
import os
from dotenv import load_dotenv

load_dotenv()

class Neo4jConnection:
    """
    Neo4j database connection handler for the SwiftBox delivery application.
    Manages graph database connections for product recommendations and user relationships.
    """
    
    def __init__(self):
        self.uri = os.getenv('NEO4J_URI', 'bolt://localhost:7687')
        self.user = os.getenv('NEO4J_USER', 'neo4j')
        self.password = os.getenv('NEO4J_PASSWORD', 'password')#neo4jpassword
        self.driver = None
    
    def connect(self):
        """Establish connection to Neo4j database"""
        try:
            self.driver = GraphDatabase.driver(self.uri, auth=(self.user, self.password))
            # Test connection
            with self.driver.session() as session:
                session.run("RETURN 1")
            print("✓ Successfully connected to Neo4j")
            return True
        except Exception as e:
            print(f"✗ Failed to connect to Neo4j: {e}")
            return False
    
    def close(self):
        """Close Neo4j connection"""
        if self.driver:
            self.driver.close()
            print("✓ Neo4j connection closed")
    
    def create_user_node(self, user_id, username, email):
        """Create a user node in the graph"""
        with self.driver.session() as session:
            query = """
            MERGE (u:User {id: $user_id})
            SET u.username = $username, u.email = $email
            RETURN u
            """
            result = session.run(query, user_id=str(user_id), username=username, email=email)
            return result.single()
    
    def create_product_node(self, product_id, name, category, price):
        """Create a product node in the graph"""
        with self.driver.session() as session:
            query = """
            MERGE (p:Product {id: $product_id})
            SET p.name = $name, p.category = $category, p.price = $price
            RETURN p
            """
            result = session.run(query, 
                               product_id=str(product_id), 
                               name=name, 
                               category=category, 
                               price=float(price))
            return result.single()
    
    def create_category_node(self, category_name):
        """Create a category node in the graph"""
        with self.driver.session() as session:
            query = """
            MERGE (c:Category {name: $category_name})
            RETURN c
            """
            result = session.run(query, category_name=category_name)
            return result.single()
    
    def link_product_to_category(self, product_id, category_name):
        """Create relationship between product and category"""
        with self.driver.session() as session:
            query = """
            MATCH (p:Product {id: $product_id})
            MATCH (c:Category {name: $category_name})
            MERGE (p)-[:BELONGS_TO]->(c)
            """
            session.run(query, product_id=str(product_id), category_name=category_name)
    
    def create_purchase_relationship(self, user_id, product_id, quantity, price):
        """Create a PURCHASED relationship between user and product"""
        with self.driver.session() as session:
            query = """
            MATCH (u:User {id: $user_id})
            MATCH (p:Product {id: $product_id})
            MERGE (u)-[r:PURCHASED]->(p)
            ON CREATE SET r.quantity = $quantity, r.price = $price, r.timestamp = timestamp()
            ON MATCH SET r.quantity = r.quantity + $quantity
            RETURN r
            """
            result = session.run(query, 
                               user_id=str(user_id), 
                               product_id=str(product_id),
                               quantity=quantity,
                               price=float(price))
            return result.single()
    
    def create_viewed_relationship(self, user_id, product_id):
        """Create a VIEWED relationship between user and product"""
        with self.driver.session() as session:
            query = """
            MATCH (u:User {id: $user_id})
            MATCH (p:Product {id: $product_id})
            MERGE (u)-[r:VIEWED]->(p)
            ON CREATE SET r.count = 1, r.last_viewed = timestamp()
            ON MATCH SET r.count = r.count + 1, r.last_viewed = timestamp()
            RETURN r
            """
            result = session.run(query, user_id=str(user_id), product_id=str(product_id))
            return result.single()
    
    def get_product_recommendations(self, user_id, limit=5):
        """
        Get product recommendations based on:
        1. Products purchased by similar users
        2. Products in same categories as user's purchases
        3. Popular products the user hasn't purchased
        """
        with self.driver.session() as session:
            query = """
            MATCH (u:User {id: $user_id})-[:PURCHASED]->(p:Product)<-[:PURCHASED]-(other:User)
            WITH u, other, COUNT(p) as similarity
            ORDER BY similarity DESC
            LIMIT 10
            
            MATCH (other)-[:PURCHASED]->(rec:Product)
            WHERE NOT (u)-[:PURCHASED]->(rec)
            
            RETURN DISTINCT rec.id as product_id, rec.name as name, 
                   COUNT(*) as score
            ORDER BY score DESC
            LIMIT $limit
            """
            result = session.run(query, user_id=str(user_id), limit=limit)
            return [dict(record) for record in result]
    
    def get_category_recommendations(self, user_id, limit=5):
        """Get recommendations based on user's favorite categories"""
        with self.driver.session() as session:
            query = """
            MATCH (u:User {id: $user_id})-[:PURCHASED]->(p:Product)-[:BELONGS_TO]->(c:Category)
            WITH u, c, COUNT(p) as purchases
            ORDER BY purchases DESC
            LIMIT 3
            
            MATCH (c)<-[:BELONGS_TO]-(rec:Product)
            WHERE NOT (u)-[:PURCHASED]->(rec)
            
            RETURN DISTINCT rec.id as product_id, rec.name as name, 
                   c.name as category, purchases as score
            ORDER BY score DESC, rec.name
            LIMIT $limit
            """
            result = session.run(query, user_id=str(user_id), limit=limit)
            return [dict(record) for record in result]
    
    def get_user_purchase_history(self, user_id):
        """Get all products purchased by a user"""
        with self.driver.session() as session:
            query = """
            MATCH (u:User {id: $user_id})-[r:PURCHASED]->(p:Product)
            RETURN p.id as product_id, p.name as name, 
                   r.quantity as quantity, r.price as price
            ORDER BY r.timestamp DESC
            """
            result = session.run(query, user_id=str(user_id))
            return [dict(record) for record in result]
    
    def get_popular_products(self, limit=10):
        """Get most popular products based on purchase count"""
        with self.driver.session() as session:
            query = """
            MATCH (p:Product)<-[r:PURCHASED]-()
            RETURN p.id as product_id, p.name as name, 
                   COUNT(r) as purchase_count, SUM(r.quantity) as total_quantity
            ORDER BY purchase_count DESC, total_quantity DESC
            LIMIT $limit
            """
            result = session.run(query, limit=limit)
            return [dict(record) for record in result]
    
    def clear_all_data(self):
        """Clear all nodes and relationships (use with caution!)"""
        with self.driver.session() as session:
            session.run("MATCH (n) DETACH DELETE n")
            print("✓ All Neo4j data cleared")


# Singleton instance
neo4j_db = Neo4jConnection()

import mysql.connector
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

# Database configuration
db_config = {
    'host': 'localhost',
    'user': 'root',          
    'password': 'NayaPassword123',  
    'database': 'ecommerce_platform'
}

def get_connection():
    return mysql.connector.connect(**db_config)

# ==========================================================
# PHASE 1: BRONZE LAYER (Simulate Raw Ingestion)
# ==========================================================
def ingest_to_bronze():
    print("Executing Phase 1: Ingesting raw dirty data to Bronze Layer...")
    conn = get_connection()
    cursor = conn.cursor()
    
    products_pool = [
        ('Laptop', 'Electronics', '999.99'),
        ('Smartphone', 'Electronics', '699.45'),
        ('Sneakers', 'Apparel', '85.00'),
        ('Jacket', 'Apparel', '120.50'),
        ('Coffee Maker', 'Home', '45.00')
    ]
    
    # Generate 50 raw order rows
    for _ in range(50):
        order_id = f"ORD{random.randint(10000, 99999)}"
        cust_name = fake.name()
        prod_name, cat, price = random.choice(products_pool)
        qty = str(random.randint(1, 3))
        date_str = (datetime.now() - timedelta(days=random.randint(0, 10))).strftime('%Y-%m-%d %H:%M:%S')
        
        cursor.execute("""
            INSERT INTO bronze_raw_orders (order_id, customer_name, product_name, category, price, quantity, order_date)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (order_id, cust_name, prod_name, cat, price, qty, date_str))
        
    conn.commit()
    cursor.close()
    conn.close()

# ==========================================================
# PHASE 2: SILVER LAYER (Transform, Deduplicate & Load)
# ==========================================================
def transform_bronze_to_silver():
    print("Executing Phase 2: Transforming and cleaning data into Silver Layer...")
    conn = get_connection()
    cursor = conn.cursor()
    
    # 1. Deduplicate & Populate dim_products
    cursor.execute("""
        INSERT IGNORE INTO dim_products (product_name, category, price)
        SELECT DISTINCT product_name, category, CAST(price AS DECIMAL(10,2))
        FROM bronze_raw_orders;
    """)
    conn.commit()
    
    # 2. Extract, Clean, and Load into fct_orders using ANY_VALUE() to bypass strict group rules
    cursor.execute("""
        INSERT IGNORE INTO fct_orders (order_id, customer_name, product_id, quantity, total_amount, order_date)
        SELECT 
            b.order_id,
            ANY_VALUE(b.customer_name),
            ANY_VALUE(p.product_id),
            CAST(ANY_VALUE(b.quantity) AS UNSIGNED),
            CAST(ANY_VALUE(b.quantity) AS UNSIGNED) * ANY_VALUE(p.price),
            STR_TO_DATE(ANY_VALUE(b.order_date), '%Y-%m-%d %H:%M:%S')
        FROM bronze_raw_orders b
        JOIN dim_products p ON b.product_name = p.product_name
        GROUP BY b.order_id;
    """)
    
    conn.commit()
    cursor.close()
    conn.close()
    print("ETL Pipeline Successfully Ran!")

if __name__ == "__main__":
    ingest_to_bronze()
    transform_bronze_to_silver()
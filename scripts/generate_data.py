import pandas as pd
import random
from datetime import datetime, timedelta

def generate_sales_data():
    print("Generando datos de ventas...")
    
    # Generar 1000 registros de ventas
    sales = []
    for i in range(1, 1001):
        sale = {
            'sale_id': i,
            'customer_id': random.randint(1, 100),
            'product_id': random.randint(1, 50),
            'quantity': random.randint(1, 5),
            'price': round(random.uniform(10, 200), 2),
            'sale_date': datetime.now() - timedelta(days=random.randint(0, 365))
        }
        sales.append(sale)
    
    df = pd.DataFrame(sales)
    df.to_csv('data/sales.csv', index=False)
    print("✅ Archivo data/sales.csv creado con 1000 registros")
    print(df.head())

if __name__ == "__main__":
    generate_sales_data()
def extract_data():
    """Extrae datos del bucket de Cloud Storage"""
    from google.cloud import storage
    import pandas as pd
    
    print("📥 Extrayendo datos de gs://ecommerce-data-portfolio/raw-data/sales.csv")
    
    # Leer CSV desde Cloud Storage
    df = pd.read_csv('gs://ecommerce-data-portfolio/raw-data/sales.csv')
    print(f"✅ Extraídos {len(df)} registros")
    return len(df)

def transform_data():
    """Transforma y limpia los datos"""
    import pandas as pd
    
    print("🔄 Transformando datos...")
    
    # Leer datos
    df = pd.read_csv('gs://ecommerce-data-portfolio/raw-data/sales.csv')
    
    # Transformaciones
    df['total_amount'] = df['quantity'] * df['price']
    df['sale_date'] = pd.to_datetime(df['sale_date'])
    
    # Guardar datos transformados
    df.to_csv('gs://ecommerce-data-portfolio/processed-data/sales_clean.csv', index=False)
    print(f"✅ {len(df)} registros transformados y guardados")

def load_data():
    """Carga datos a BigQuery"""
    from google.cloud import bigquery
    
    print("📤 Cargando datos a BigQuery...")
    
    client = bigquery.Client()
    
    # Configurar carga desde Cloud Storage
    job_config = bigquery.LoadJobConfig(
        source_format=bigquery.SourceFormat.CSV,
        skip_leading_rows=1,
        autodetect=True,
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
    )
    
    uri = "gs://ecommerce-data-portfolio/processed-data/sales_clean.csv"
    table_id = "ecommerce-etl-portfolio.ecommerce_analytics.sales_processed"
    
    load_job = client.load_table_from_uri(uri, table_id, job_config=job_config)
    load_job.result()
    
    print("✅ Datos cargados a BigQuery exitosamente")
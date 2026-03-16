import csv
import psycopg2

def save_cleaned_csv(records, file_path):
    if not records:
        return
    
    # keys = records[0].keys()

    first_record = None

    with open(file_path, "w", newline="") as file:
        # writer = csv.DictWriter(file, fieldnames=keys)
        writer = None

        for record in records:
            if first_record is None:
                first_record = record
                keys = record.keys()

                writer = csv.DictWriter(file, fieldnames = keys)
                writer.writeheader()
            
            writer.writerow(record)
        # writer.writeheader()

        # writer.writerows(records)

def load_into_database(records):

    conn = psycopg2.connect(
        host = "localhost",
        database = "logdb",
        user = "admin",
        password = "admin",
        port = 5432
    )

    cursor = conn.cursor()
    
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        id SERIAL PRIMARY KEY,
        user_id INTEGER,
        product_id TEXT,
        price NUMERIC,
        currency TEXT,
        country TEXT,
        timestamp TIMESTAMP
    )
    """)

    cursor.execute("TRUNCATE TABLE transactions RESTART IDENTITY")

    values = []
    
    for r in records:
        values.append((
            r["user_id"],
            r["product_id"],
            r["price"],
            r["currency"],
            r["country"],
            r["timestamp"]
        ))
    
    try:
        cursor.executemany("""
            INSERT INTO transactions
            (user_id, product_id, price, currency, country, timestamp)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, values)
    
        conn.commit()
    
    except Exception as e:
        conn.rollback()
        print("Error inserting records:",e)

    cursor.close()
    conn.close()
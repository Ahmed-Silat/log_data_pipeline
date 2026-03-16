import csv
import json

def parse_csv_logs(file_path):
    records = []

    with open(file_path, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            # print(row)
            record = {
                "user_id": row.get("user_id"),
                "timestamp": row.get("timestamp"),
                "product_id": row.get("product_id"),
                "price": row.get("price"),
                "currency": row.get("currency"),
                "country": row.get("location")
            }
            # print(f"processing loop: {row}")
            # records.append(record)
            yield record
    # print(records)
    # return records

def parse_json_logs(file_path):
    records = []

    with open(file_path, "r") as file:
        data = json.load(file)
        # print(data)
        for row in data:
            # print(row)
            record = {
                "user_id": row.get("user"),
                "timestamp": row.get("time"),
                "product_id": row.get("product"),
                "price": row.get("price"),
                "currency": "USD",
                "country": row.get("country")
            }

            # records.append(record)
            yield record
    # print(records)
    # return records
import logging
from datetime import datetime

seen_records = set()


def parse_timestamp(ts):
    formats = [
        "%Y-%m-%d %H:%M:%S",
        "%Y/%m/%d %H:%M:%S",
        "%Y-%m-%dT%H:%M:%SZ",
        "%d-%m-%Y %I:%M %p"
    ]

    for fmt in formats:
        try:
            dt = datetime.strptime(ts, fmt)
            return dt.strftime("%Y-%m-%d %H:%M:%S")
        except:
            continue

    return None

def clean_price(price):

    try:
        price = float(price)

        if price <= 0:
            return None

        return price
    
    except:
        return None
    
def clean_record(record):
    user_id = record.get("user_id")

    if not user_id:
        logging.warning("Missing user_id")
        return (None, "invalid")
    
    timestamp = parse_timestamp(record.get("timestamp"))

    if not timestamp:
        logging.warning("Invalid timestamp")
        return (None, "invalid")
    
    price = clean_price(record.get("price"))

    if price is None:
        logging.warning("Invalid price")
        return (None, "invalid")
    
    country = record.get("country")

    if not country:
        country = "UNKNOWN"

    key = (user_id, timestamp, record.get("product_id"))

    if key in seen_records:
        logging.info("Duplicate record skipped")
        return (None, "duplicate")
    
    seen_records.add(key)

    cleaned = {
        "user_id": int(float(user_id)),
        "timestamp": timestamp,
        "product_id": record.get("product_id"),
        "price": price,
        "currency": record.get("currency"),
        "country": country
    }

    return (cleaned, "clean")

def clean_data(records):
    cleaned_records = []
    total = 0
    cleaned_count = 0
    invalid_count = 0
    duplicate_count = 0

    for record in records:
        # print(f'record: {record}')
        total += 1

        cleaned, status = clean_record(record)

        if status == "clean":
            # cleaned_records.append(cleaned)
            cleaned_count += 1
            yield cleaned

        elif status == "invalid":
            invalid_count += 1
        
        else:
            duplicate_count += 1

    print(f"Total raw records: {total}")
    print(f"Invalid records: {invalid_count}")
    print(f"Duplicate records: {duplicate_count}")
    print(f"Cleaned records: {cleaned_count}")

    return cleaned_records
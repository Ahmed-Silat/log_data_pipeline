import logging
from itertools import chain, tee

from scripts.Extract import parse_csv_logs, parse_json_logs
from scripts.Transform import clean_data
from scripts.Load import save_cleaned_csv, load_into_database


logging.basicConfig(
    filename = "logs/pipeline.log",
    level = logging.INFO,
    format = "%(asctime)s - %(levelname)s - %(message)s"
)

def main():

    print("Reading raw logs...")

    csv_logs = parse_csv_logs("data/messy_web_logs.csv")
    json_logs = parse_json_logs("data/raw_mobile_logs.json")

    all_logs = chain(csv_logs, json_logs)

    print("Cleaning data...")

    cleaned = clean_data(all_logs)

    csv_stream, db_stream = tee(cleaned)

    print("Saving cleaned CSV...")

    save_cleaned_csv(csv_stream, "cleaned/cleaned_logs.csv")

    print("Loading into database...")

    load_into_database(db_stream)

    print("Pipeline completed successfully")


if __name__ == "__main__":
    main()
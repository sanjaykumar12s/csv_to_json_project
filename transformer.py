import csv
import json 
import logging
from datetime import datetime

logging.basicConfig(
    filename='data_processing.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

try:
    with open('sales_Data.csv', 'r', newline='') as file:
        reader = csv.DictReader(file)
        sales_data = [row for row in reader]
    logging.info("CSV file 'sales_Data.csv' read successfully.")

    clean_data = []
    for row in sales_data:
        if not row.get('item') or not row.get('date'):
            logging.warning(f"Skipping invalid row: {row}")
            continue

        try:
            parsed_date = datetime.strptime(row['date'], "%d-%m-%Y")
            row['date'] = parsed_date.strftime('%Y-%m-%d')
        except Exception:
            logging.warning(f"Skipping row with invalid date format: {row}")
            continue

        try:
            row['price'] = int(row['price'])
        except (ValueError, TypeError):
            logging.warning(f"Skipping row with invalid price: {row}")
            continue

        clean_data.append(row)

    logging.info(f"Data cleaning completed. {len(clean_data)} valid rows retained.")

    with open('clean_sales_data.json', 'w') as file:
        json.dump(clean_data, file, indent=4)

    logging.info("Cleaned data written to 'clean_sales_data.json' successfully.")

except FileNotFoundError:
    logging.error("CSV file 'sales_Data.csv' not found.")
except Exception as e:
    logging.exception(f"Unexpected error occurred: {e}")
finally:
    logging.info("Data processing script completed.")



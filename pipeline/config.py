import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

RAW_FILE = os.path.join(BASE_DIR,"data/raw/sales_data.csv")
PROCESSED_DIR = os.path.join(BASE_DIR, "data/processed")

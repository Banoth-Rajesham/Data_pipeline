from pipeline.extract import extract
from pipeline.transform import transform
from pipeline.analyze import analyze
from pipeline.load import load, load_to_db
from pipeline.config import RAW_FILE
from utils.logger import setup_logger
import logging


def run_pipeline():
    # setup logging first
    setup_logger()
    logging.info("Pipeline started")
    print("=" * 50)
    print("SALES DATA PIPELINE EXECUTION START")
    print("=" * 50)

    # extract
    print("\n[1/5] Extracting data...")
    data = extract(RAW_FILE)

    # transform
    print("\n[2/5] Transforming data...")
    clean = transform(data)

    # analyze
    print("\n[3/5] Analyzing data...")
    analyze(clean)

    # load
    print("\n[4/5] Loading data...")
    load(clean)
    load_to_db(clean)

    print("\n[5/5] Pipeline complete!")
    print("=" * 50)
    logging.info("Pipeline completed successfully")


if __name__ == "__main__":
    run_pipeline()
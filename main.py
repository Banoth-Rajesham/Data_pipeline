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

    # extract
    data = extract(RAW_FILE)

    # transform
    clean = transform(data)

    # analyze
    analyze(clean)

    # load
    load(clean)
    load_to_db(clean)

    logging.info("Pipeline completed successfully")


if __name__ == "__main__":
    run_pipeline()
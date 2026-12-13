import logging

from src.ingestion.api_client import fetch_api_data


def extract_data():
    """
    Extract data from the API and handle errors.
    """

    try:
        data = fetch_api_data()
        return data
    except Exception as e:
        logging.error(f"Error during data extraction: {e}")
        raise
    




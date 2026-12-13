import logging
import time

import requests

from config.settings import (
    BASE_URL,
    REQUEST_TIMEOUT,
    MAX_RETRIES,
    BASE_DELAY,
    FACTOR,
    RETRYABLE_STATUS_CODES,
)

logger = logging.getLogger(__name__)


class ArcGISError(RuntimeError):
    """Raised when the API fails permanently or returns an error payload."""


def _backoff(attempt):
    time.sleep(BASE_DELAY * (FACTOR ** attempt))


def fetch_api_data(params, url=BASE_URL, session=None):
    """Send one query to the ArcGIS endpoint with retries; return the parsed JSON dict."""
    http = session or requests
    query = {**params, "f": "json"}
    last_error = None

    for attempt in range(MAX_RETRIES):
        try:
            response = http.get(url, params=query, timeout=REQUEST_TIMEOUT)
        except (requests.Timeout, requests.ConnectionError) as e:
            last_error = f"{type(e).__name__}: {e}"
            logger.warning("Attempt %d/%d failed: %s", attempt + 1, MAX_RETRIES, last_error)
        else:
            if response.status_code in RETRYABLE_STATUS_CODES:
                last_error = f"HTTP {response.status_code}"
                logger.warning("Attempt %d/%d: %s", attempt + 1, MAX_RETRIES, last_error)
            elif response.status_code != 200:
                raise ArcGISError(f"Non-retryable HTTP status: {response.status_code}")
            else:
                try:
                    data = response.json()
                except ValueError as e:
                    last_error = f"Invalid JSON: {e}"
                    logger.warning("Attempt %d/%d: %s", attempt + 1, MAX_RETRIES, last_error)
                else:
                    if not isinstance(data, dict):
                        raise ArcGISError("Unexpected response format (not a JSON object).")
                    if "error" in data:
                        logger.error("ArcGIS error: %s", data['error'])
                        raise ArcGISError(f"ArcGIS error: {data['error']}")
                    if not isinstance(data['features'], list):
                        logger.error("Unexpected response format (not a JSON object).")
                        raise ArcGISError("Unexpected response format (not a JSON object).")
                    if "error" in data:
                        raise ArcGISError(f"ArcGIS error: {data['error']}")
                    return data

        if attempt < MAX_RETRIES - 1:
            _backoff(attempt)

    raise ArcGISError(f"Failed after {MAX_RETRIES} attempts. Last error: {last_error}")
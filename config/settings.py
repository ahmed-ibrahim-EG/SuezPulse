from pathlib import Path


# ==========================================
# 1. API CONFIGURATION
# ==========================================

LAYER_URL = (
    "https://services9.arcgis.com/weJ1QsnbMYJlCHdG/"
    "arcgis/rest/services/Daily_Chokepoints_Data/"
    "FeatureServer/0"
)

# Layer metadata (maxRecordCount, fields, objectIdField) is read from LAYER_URL
BASE_URL = f"{LAYER_URL}/query"

PORT_ID_FIELD = "portid"  # CONFIRM from explore output
PORT_ID = "chokepoint1"   # Suez Canal

START_DATE = "2019-01-01"

# None means retrieve the latest available data
END_DATE = None


# ==========================================
# 2. API REQUEST PARAMETERS
# ==========================================
# NOTE: "f=json" is added by the API client.
# NOTE: the date filter is built in extract.py (syntax depends on the field type).

API_PARAMS = {
    "where": f"{PORT_ID_FIELD} = '{PORT_ID}'",
    "outFields": "*",
    "returnGeometry": "false",
}

REQUEST_TIMEOUT = 30

MAX_RETRIES = 3
BASE_DELAY = 1
FACTOR = 2
RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}


# ==========================================
# 3. PAGINATION CONFIGURATION
# ==========================================

# None = use the server's maxRecordCount (read at runtime).
# A number = request a smaller page, never larger than the server limit.
REQUESTED_PAGE_SIZE = None

INITIAL_OFFSET = 0

# None = use objectIdField from the layer metadata (read at runtime)
ORDER_BY_FIELD = None

# Safety guard against infinite loops, NOT a record limit assumption
MAX_PAGES = 1000


# ==========================================
# 4. BRONZE STORAGE CONFIGURATION
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"

RAW_DATA_DIR = DATA_DIR / "raw"

SAMPLES_DIR = DATA_DIR / "samples"

RAW_FILE_FORMAT = "json"

RAW_ENCODING = "utf-8"


# ==========================================
# 5. INGESTION METADATA
# ==========================================

INGESTION_TIMEZONE = "UTC"

SOURCE_NAME = "IMF PortWatch"

DATASET_NAME = "Daily_Chokepoints_Data"

DATE_FIELD = "date"  # CONFIRM exact name and type (esriFieldTypeDate) from explore output

UNIQUE_KEY = [PORT_ID_FIELD, DATE_FIELD]


# ==========================================
# 6. VALIDATION CONFIGURATION
# ==========================================

# Missing dates are reported as gaps, never treated as zero traffic
EXPECTED_START_DATE = START_DATE


# ==========================================
# 7. LOGGING CONFIGURATION
# ==========================================

LOG_LEVEL = "INFO"
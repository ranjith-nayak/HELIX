# ============================================================
# HELIX DATABASE CONFIGURATION
# ============================================================

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

DB_CONFIG = {

    "host": os.getenv("DB_HOST", "localhost"),

    "user": os.getenv("DB_USER", "root"),

    "password": os.getenv("DB_PASSWORD", ""),

    "database": os.getenv("DB_NAME", "AstraNova_OLTP")

}

# ============================================================
# DATASET PATHS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

RAW_DATA = PROJECT_ROOT / "Dataset" / "Raw"

PROCESSED_DATA = PROJECT_ROOT / "Dataset" / "Processed"

STAGING_DATA = PROJECT_ROOT / "Dataset" / "Staging"

WAREHOUSE_DATA = PROJECT_ROOT / "Dataset" / "Warehouse"
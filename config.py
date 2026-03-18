import os
from pathlib import Path

# Base directory of the project
BASE_DIR = Path(__file__).resolve().parent

# Database file (default to the bundled FDB in the repo)
DB = os.getenv("WINRFID_DB", str(BASE_DIR / "WINRFID001.FDB"))

# Firebird client library path (can be overridden via env)
FBCLIENT = os.getenv("WINRFID_FBCLIENT", r"C:\smartq\Firebird-5.0.3.1683-0-windows-x64\fbclient.dll")

# Database credentials (can be overridden via env)
DB_USER = os.getenv("WINRFID_DB_USER", "SYSDBA")
DB_PASSWORD = os.getenv("WINRFID_DB_PWD", "masterkey")

# Assets directory (images); default to repo root
ASSETS_DIR = os.getenv("WINRFID_ASSETS", str(BASE_DIR))

# Development mode flag (if set to 1/true, DB connections can be mocked)
DEV_MODE = os.getenv("WINRFID_DEV_MODE", "0").lower() in ("1", "true", "yes")

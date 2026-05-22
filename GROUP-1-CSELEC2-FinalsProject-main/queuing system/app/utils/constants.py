from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]
QUEUE_DATA_FILE = ROOT_DIR / "app" / "database" / "queue_data.json"
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"
REFRESH_INTERVAL_MS = 1000

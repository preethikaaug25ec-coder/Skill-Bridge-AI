import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_DIR = BASE_DIR / 'database'
DATABASE_PATH = DB_DIR / 'skillbridge.db'
SECRET_KEY = os.getenv('SKILLBRIDGE_SECRET_KEY', 'dev-key-skillbridge-local')
DEBUG = os.getenv('FLASK_DEBUG', '1') == '1'

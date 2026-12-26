import os
from datetime import timedelta, timezone
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BBOX = '55.57,37.35,55.92,37.85'
MSC_TZ = timezone(timedelta(hours=3))
TOKEN = os.getenv('TOKEN_AQICN')

# БД
DB_HOST = os.getenv('DB_HOST', 'db')
DB_PORT = int(os.getenv('DB_PORT', 5432))
DB_NAME = os.getenv('DB_NAME', 'aqi_db')
DB_USER = os.getenv('DB_USER', 'postgres')
DB_PASSWORD = os.getenv('DB_PASSWORD', '')

STATE_FILE = Path('/app/data/.stations_update.json')

def get_db_dsn():
    return f"host={DB_HOST} port={DB_PORT} dbname={DB_NAME} user={DB_USER} password={DB_PASSWORD}"
import logging
from pathlib import Path

import psycopg2

from aqi_parser.config import get_db_dsn
from aqi_parser.db import save_stations
from aqi_parser.parser import fetch_stations
from logger import setup_logger

logger = logging.getLogger('aqi_parser.init_pg_db')

loc_state_file = Path('data/.stations_update.json')
loc_state_file.parent.mkdir(parents=True, exist_ok=True)
loc_state_file.touch(exist_ok=True)

conn = psycopg2.connect(get_db_dsn())
cur = conn.cursor()


def init_db():
    cur.execute('''
    CREATE TABLE IF NOT EXISTS Station (
        id SERIAL PRIMARY KEY,
        coord_key TEXT UNIQUE,
        uid INTEGER UNIQUE,
        name TEXT,
        lat REAL,
        lon REAL,
        network TEXT
    )
    ''')

    cur.execute('''
    CREATE TABLE IF NOT EXISTS AirOfficial (
        id SERIAL PRIMARY KEY,
        station_id INTEGER REFERENCES Station(id) ON DELETE CASCADE,
        time TIMESTAMP,
        dominantpol TEXT,
        aqi INTEGER,
        pm25 REAL,
        pm10 REAL,
        no2 REAL,
        o3 REAL,
        co REAL,
        so2 REAL,
        temp REAL,
        hum REAL,
        press REAL,
        dew REAL,
        wind REAL,
        wind_gust REAL,
        UNIQUE (time, station_id)
    )
    ''')

    cur.execute('''
    CREATE TABLE IF NOT EXISTS AirCitizen (
        id SERIAL PRIMARY KEY,
        station_id INTEGER REFERENCES Station(id) ON DELETE CASCADE,
        time TIMESTAMP,
        dominantpol TEXT,
        aqi INTEGER,
        pm25 REAL,
        pm10 REAL,
        UNIQUE (time, station_id)
    )
    ''')
    
    # Получаем данные и сохраняем станции
    st_data = fetch_stations()
    save_stations(cur, loc_state_file, st_data) 
    
    conn.commit()
    cur.close()
    conn.close()

if __name__ == "__main__":
    setup_logger()
    logger.info('Starting DB initialization')
    init_db()
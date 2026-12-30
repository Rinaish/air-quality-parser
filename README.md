# AQI Moscow Tracker
[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=fff)](#)
[![Postgres](https://img.shields.io/badge/Postgres-%23316192.svg?logo=postgresql&logoColor=white)](#)
[![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=fff)](#)
![MIT License](https://img.shields.io/badge/MIT%20License-FFFAFA)

[Русский](#aqi-moscow-tracker) | [English](#aqi-moscow-tracker-1)
### ETL-система мониторинга качества воздуха (AQICN API)

- Сбор данных с 30 официальных и 50 частных станций измерения AQI (Air Quality Index) круглосуточно по расписанию.
- Нормализация данных, разделение на официальные/частные станции, хеширование координат для связности.
- Загрузка в PostgreSQL с проверкой уникальности.
- Логирование ошибок, автоматический перезапуск при сбоях, тесты на корректность парсинга.

#### База данных

**`Station`** - обновляемый справочник станций (`coord_hash` - хэш координат используется для связи)<br>
**`AirOfficial`** - полные данные с официальных станций (полный набор: AQI, PM, NO2, CO, погода)<br>
**`AirCitizen`** - неполные данные с частных станций (только AQI, PM2.5, PM10)<br>

## Стек

- Python 3.11 (Requests, Tenacity, PostgreSQL)
- PostgreSQL (Хранение)
- Docker (Автозапуск)
- Supercronic (Расписание)

## Структура

AQICN API --> collector (Supercronic) --> PostgreSQL (volume)

## Примеры
_Станции получены в пределах заданного bbox в запросе. Bounding Box для Москвы: `latlng=55.57,37.35,55.92,37.85`.<br>_


![Логи парсера](images/logs.png)

## Запуск

**1. Клонируй:**
```bash
git clone https://github.com/Rinaish/air-quality-parser.git
cd air-quality-parser
```

**2. Зарегистрируйся на [AQICN API Token](https://aqicn.org/data-platform/token/ru/) и получи токен API**

**3. Настрой токен в .env и параметры БД**
```bash
cp .env.example .env
```

**4. Запусти**
```bash
docker compose up --build -d
```

## Дисклеймер 
- Атрибуция: [World Air Quality Index Project](https://waqi.info/) и исходные поставщики данных, включая [Moscow State environmental monitoring](https://mosecom.mos.ru/) для официальных станций (Мосэкомониторинг).
- Данные являются неофициальными, не прошли полную верификацию и могут быть изменены в любое время. Они не предназначены для официальных сравнений, отчетов или медицинских рекомендаций.

---

<br>

# AQI Moscow Tracker

### Air Quality Monitoring ETL System (AQICN API)

- Collects data from 30 official and 50 private AQI (Air Quality Index) monitoring stations around the clock according to a schedule.
- Normalizes the data and separates official and private stations, while hashing coordinates for linkage.
- Loads data into PostgreSQL with uniqueness checks.
- Logs errors, automatically restarts on failures, and includes tests for parsing correctness.

#### Database

**`Station`** - an updatable station directory (`coord_hash` - coordinate hash used for linkage)<br>
**`AirOfficial`** - complete data from official stations (full set: AQI, PM, NO2, CO, weather)<br>
**`AirCitizen`** - incomplete data from private stations (only AQI, PM2.5, PM10)<br>

## Tech Stack

- Python 3.11 (Requests, Tenacity, PostgreSQL)
- PostgreSQL (Storage)
- Docker (Automatic startup)
- Supercronic (Scheduling)

## Structure

AQICN API --> collector (Supercronic) --> PostgreSQL (volume)

## Examples
_Stations are obtained within the specified bounding box in the request. The Moscow bounding box is: `latlng=55.57,37.35,55.92,37.85`.<br>_


![Parser Logs](images/logs.png)

## Getting Started

**1. Clone:**
```bash
git clone https://github.com/Rinaish/air-quality-parser.git
cd air-quality-parser
```

**2. Register for an [AQICN API Token](https://aqicn.org/data-platform/token/) and obtain an API token**

**3. Configure the token in .env and set the database parameters**
```bash
cp .env.example .env
```

**4. Start**
```bash
docker compose up --build -d
```

## Disclaimer
- Attribution: [World Air Quality Index Project](https://waqi.info/) and the original data providers, including [Moscow State Environmental Monitoring](https://mosecom.mos.ru/) for official stations (MosEcoMonitoring).
- The data is unofficial, has not undergone full verification, and may change at any time. It is not intended for official comparisons, reports, or medical recommendations.

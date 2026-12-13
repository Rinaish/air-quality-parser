FROM python:3.11-slim
ENV PYTHONUNBUFFERED=1 

WORKDIR /app/
COPY aqi_parser/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY aqi_parser/ ./aqi_parser/
COPY logger.py .
COPY init_db.py .

# Latest releases available at https://github.com/aptible/supercronic/releases
ENV SUPERCRONIC_URL=https://github.com/aptible/supercronic/releases/download/v0.2.49/supercronic-linux-amd64 \
    SUPERCRONIC_SHA1SUM=e63c11a9726b775a6a11801e81af4f3fb926aa68 \
    SUPERCRONIC=supercronic-linux-amd64

RUN apt-get update && apt-get install -y --no-install-recommends \
        curl ca-certificates \
    && rm -rf /var/lib/apt/lists/*

RUN curl -fsSLO "$SUPERCRONIC_URL" \
 && echo "${SUPERCRONIC_SHA1SUM}  ${SUPERCRONIC}" | sha1sum -c - \
 && chmod +x "$SUPERCRONIC" \
 && mv "$SUPERCRONIC" "/usr/local/bin/${SUPERCRONIC}" \
 && ln -s "/usr/local/bin/${SUPERCRONIC}" /usr/local/bin/supercronic

COPY aqi_parser/crontab /app/crontab

# CMD ["supercronic", "/app/crontab"]
CMD ["sh", "-c", "python init_db.py && supercronic /app/crontab"]
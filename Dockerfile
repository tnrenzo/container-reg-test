FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY --chown=1000:1000 src/ /app

RUN mkdir /data && chown 1000:1000 /data

USER 1000:1000

EXPOSE 9090
VOLUME ["/data"]

CMD ["gunicorn", "main:app", "-k", "uvicorn_worker.UvicornWorker", "-w", "1", "-b", "0.0.0.0:9090"]


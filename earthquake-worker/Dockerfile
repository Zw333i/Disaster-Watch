FROM python:3.9-slim
RUN pip install requests psycopg2-binary

WORKDIR /app
COPY worker.py .
CMD ["python", "-u", "worker.py"]
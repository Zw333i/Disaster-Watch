FROM python:3.9-slim

RUN pip install flask psycopg2-binary gunicorn python-dotenv

WORKDIR /app

COPY . .

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
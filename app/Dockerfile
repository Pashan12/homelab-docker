FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1

RUN useradd --create-home appuser

WORKDIR /app

COPY app.py .

USER appuser

EXPOSE 8000

CMD ["python3", "app.py"]

FROM python:3.12-alpine3.22

LABEL maintainer="irahromska@gmail.com"

ENV PYTHONUNBUFFERED 1

WORKDIR /app

COPY requirements.txt requirements.txt

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p /files/media && \
    adduser -D -H django-user && \
    chown -R django-user /files/media && \
    chmod -R 755 /files/media

USER django-user

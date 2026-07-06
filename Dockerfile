FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /app

# Install system dependencies (needed for psycopg2/postgres)
RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc libpq-dev \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements/ /app/requirements/
# Assuming you have a base.txt or similar in requirements/
RUN pip install --upgrade pip && pip install -r requirements/base.txt

# Copy the Django project
COPY . /app/

EXPOSE 8000
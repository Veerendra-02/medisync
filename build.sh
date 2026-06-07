#!/usr/bin/env bash
# exit on error
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate

# Create a superuser automatically if one doesn't exist
python manage.py createsuperuser --noinput || true
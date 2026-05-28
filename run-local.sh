#!/bin/bash
uv run manage.py makemigrations
uv run manage.py collectstatic --noinput
uv run manage.py runserver

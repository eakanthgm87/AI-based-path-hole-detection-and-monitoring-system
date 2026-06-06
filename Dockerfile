FROM python:3.11-slim

WORKDIR /app
ENV PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --upgrade pip && pip install -r requirements.txt

COPY . .

ENV DJANGO_SETTINGS_MODULE=manhole_project.settings

RUN python manage.py collectstatic --noinput

CMD ["gunicorn", "manhole_project.wsgi:application", "--bind", "0.0.0.0:8000"]

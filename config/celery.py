import os
from celery import Celery

# 1. Tell Celery where Django settings are
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

# 2. Create the app and find every tasks.py
app = Celery("config")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
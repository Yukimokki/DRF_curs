from __future__ import absolute_import, unicode_literals
import os
from celery import Celery

# Environment installation for the project
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

# object creation Celery
app = Celery("config")

# load setting from file Django
app.config_from_object("django.conf:settings", namespace="CELERY")

# Automatic check and task registration from files tasks.py in Django apps
app.autodiscover_tasks()

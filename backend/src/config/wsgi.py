"""
WSGI config for config project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/
"""

import os
from django.core.wsgi import get_wsgi_application
from config.env import get_env

exec_type = (get_env("DJANGO_EXECUTABLE_TYPE", "development", allow_empty=False) or "development").lower()

if exec_type not in {"development", "release"}:
    raise ValueError(f"Unsupported DJANGO_EXECUTABLE_TYPE: {exec_type!r}")
os.environ.setdefault("DJANGO_SETTINGS_MODULE", f"config.settings.{exec_type}")

application = get_wsgi_application()

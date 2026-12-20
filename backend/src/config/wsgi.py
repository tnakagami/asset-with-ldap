"""
WSGI config for config project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/
"""

import os
from django.core.wsgi import get_wsgi_application
from .env import set_default_setting_module

set_default_setting_module("DJANGO_EXECUTABLE_TYPE")
application = get_wsgi_application()

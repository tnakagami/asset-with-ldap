#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys
from config.env import get_env

def main():
    """Run administrative tasks."""
    exec_type = (get_env("DJANGO_EXECUTABLE_TYPE", "development", allow_empty=False) or "development").lower()

    if exec_type not in {"development", "release"}:
        raise ValueError(f"Unsupported DJANGO_EXECUTABLE_TYPE: {exec_type!r}")
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", f"config.settings.{exec_type}")

    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()

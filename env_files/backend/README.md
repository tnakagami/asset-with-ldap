## Environment file for Django
Create `.env` file by following the table.

| Name | Detail | Example |
| :--- | :--- | :--- |
| `DJANGO_EXECUTABLE_TYPE` | Definition of executive type (development or release) | development |
| `DJANGO_WWW_VHOST` | Virtual host list | www.example.com,site1.example.com |
| `DJANGO_TRUSTED_ORIGINS` | Trusted origin list | http://www.example.com,https://site1.example.com |
| `DJANGO_SECRET_KEY` | Secret key using Django | django-insecure-key |
| `DJANGO_LANGUAGE_CODE` | Language code of Django | en, ja, etc. |
| `DJANGO_IS_SECURE_COOKIE` | Use secure cookie as downloading stocks | True, False |

Please see [`env.sample`](./env.sample) for details.
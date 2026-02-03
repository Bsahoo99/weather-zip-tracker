# Weather Zip Tracker

A Django app that saves US zip codes and fetches their current weather from OpenWeather on the server side.

## Overview

Users add zip codes through the front end. The Django backend calls the OpenWeather API using the `requests` library and stores the temperature in a SQLite-backed `ZipCode` model. The front-end JS never contacts the external API directly — all requests go through Django endpoints. Note: the API key is currently hardcoded in `views.py`.

## Requirements

- Python 3.10+
- Django 5.0
- requests

## Project Structure

```
weather-zip-tracker/
├── manage.py
├── requirements.txt
├── .gitignore
├── README.md
├── django_project/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── mysite/
    ├── __init__.py
    ├── admin.py
    ├── apps.py
    ├── models.py           # User and ZipCode models
    ├── views.py            # API call to OpenWeather + JsonResponse endpoints
    ├── tests.py
    ├── migrations/
    │   ├── __init__.py
    │   └── 0001_initial.py
    ├── static/
    │   ├── css/
    │   │   └── style.css
    │   └── js/
    │       └── app.js      # Frontend fetch calls to Django endpoints
    └── templates/
        └── index.html
```

## Usage

```bash
pip3 install -r requirements.txt
python3 manage.py migrate
python3 manage.py runserver
```

Open `http://127.0.0.1:8000` in a browser.

## Key Files

| File | What it does |
|------|--------------|
| `manage.py` | Django project entry point |
| `django_project/urls.py` | Root URL routing |
| `mysite/models.py` | `User` and `ZipCode` models |
| `mysite/views.py` | Server-side OpenWeather API call; returns `JsonResponse` |
| `mysite/static/js/app.js` | Front-end fetch calls to the Django endpoints |
| `mysite/templates/index.html` | Main page template |
| `mysite/static/css/style.css` | Page styling |

## Author

Biswajeet Sahoo

## License

MIT License

# JWT Authentication API

A Django REST Framework backend implementing token-based authentication using JSON Web Tokens (JWT). Provides secure user registration, login, and protected endpoints.

## Features

- User registration
- Login with JWT token generation
- Protected routes requiring a valid access token
- Token-based authentication (no server-side sessions)

## Tech Stack

- Python
- Django
- Django REST Framework
- djangorestframework-simplejwt

## Project Structure
jwt-auth/
auth_api/
accounts/ # User models, serializers, views for auth
auth_api/ # Project settings, URLs
manage.py
requirements.txt


## Running Locally

```bash
git clone https://github.com/Abdullah447-code/JWT-authentication.git
cd jwt-auth/auth_api
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Server runs at `http://127.0.0.1:8000`.

## Author

Abdullah — BBIT student at Virtual University of Pakistan, learning full-stack development.

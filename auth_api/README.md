# Simple JWT Auth API

A small Django REST Framework project for learning and showcasing JWT authentication.

## Setup

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
py manage.py migrate
py manage.py test
py manage.py runserver
```

The API runs at `http://127.0.0.1:8000/`.

## Endpoints

| Method | URL          | Auth       | Description                                    |
| ------ | ------------ | ---------- | ---------------------------------------------- |
| POST   | `/register/` | No         | Create a user and receive JWT tokens           |
| POST   | `/login/`    | No         | Login with username and password               |
| POST   | `/refresh/`  | No         | Create a new access token from a refresh token |
| GET    | `/profile/`  | Bearer JWT | View the logged-in user's profile              |

## Register

```json
{
  "username": "maya",
  "email": "maya@example.com",
  "password": "strong-pass-123"
}
```

For protected requests, send `Authorization: Bearer <access-token>`.

# Practice 04 — AES Encryption with Django

Django web app that demonstrates **AES-256-CBC transparent encryption** for all API requests/responses.

## What it does

- User authentication (login/logout)
- CRUD for users
- All API calls are encrypted with AES-256-CBC via a custom middleware
- Client sends `X-Encrypted: true` header → middleware decrypts request body and encrypts JSON response automatically

## Requirements

- Python 3.10+

## Setup

```bash
# 1. Clone the repo
git clone <repo-url>
cd practice-04-encode

# 2. Create and activate virtual environment
python -m venv venv
source venv/bin/activate       # Linux/Mac
venv\Scripts\activate          # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Apply migrations
python manage.py migrate

# 5. Create a superuser (optional)
python manage.py createsuperuser

# 6. Run the server
python manage.py runserver
```

Open [http://localhost:8000](http://localhost:8000) in your browser.

## AES Configuration

Keys are defined in `config/settings.py`:

| Setting | Value | Description |
|---|---|---|
| `AES_SECRET_KEY` | 32-byte string | AES-256 key |
| `AES_IV` | 16-byte string | CBC initialization vector |

> These are hardcoded for development/demo purposes only.

## Encryption protocol

To call an API endpoint with encryption:

1. Encrypt the JSON payload with AES-256-CBC using the key and IV above
2. Base64-encode the result
3. Send as `{ "data": "<base64>" }` with header `X-Encrypted: true`
4. The response will also come encrypted as `{ "data": "<base64>" }`

## Project structure

```
practice-04-encode/
├── accounts/        # Auth and user management
├── encryption/      # AES utils + middleware
├── config/          # Django settings and URLs
├── templates/       # HTML templates
├── static/          # Static files
└── manage.py
```

## Default credentials

No default user is created automatically. Use `python manage.py createsuperuser` or register via the admin panel at `/admin/`.

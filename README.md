# Social Auth

social-auth app with Django. Sign up, post stuff, like posts, filter by location.

## Features
- JWT auth (signup/login)
- CRUD posts with locations
- Like/unlike posts
- Location filter
- Simple HTML/JS frontend

## Tech
- Django 5.2 + DRF
- SQLite (dev), PostgreSQL (prod)
- JWT tokens
- Vanilla JS/HTML

## Setup
1. `cd "c:\Users\Oluwafemii\Desktop\social auth micotech"`
2. `python -m venv venv`
3. Activate venv (Windows: `.\venv\Scripts\Activate.ps1`)
4. `pip install -r requirements.txt`
5. `python manage.py migrate`
6. `python manage.py runserver`
7. Open `http://127.0.0.1:8000/`

## API Quick Ref

### Auth
- `POST /signup/` - Create account
- `POST /login/` - Get JWT token

### Posts
- `GET /posts/` - List posts (add `?location=X` to filter)
- `POST /posts/` - Create post
- `GET /posts/<id>/` - Get one post
- `PUT /posts/<id>/` - Update your post
- `DELETE /posts/<id>/` - Delete your post

### Likes
- `POST /posts/<id>/likes/` - Like post
- `DELETE /posts/<id>/likes/` - Unlike post

## Frontend
Open the app, sign up/login, create posts, like/edit/delete your own. Filter by location.

## Code Structure
- `accounts/` - Auth stuff
- `posts/` - Posts and likes
- `frontend/templates/index.html` - Frontend code
- `socialauth/` - Django config

## Issues?
- DB broken? `rm db.sqlite3 && python manage.py migrate`
- Venv issues? `powershell -ExecutionPolicy Bypass -Command "& '.\venv\Scripts\Activate.ps1'"`

## Notes
- Only edit/delete your own posts

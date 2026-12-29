# Task 2 – Social Media Platform

A mini social networking application built with HTML, CSS, Python and Django.

## Features
- User registration, login and logout
- User profile pages
- Create text posts
- Like and unlike posts
- Add comments to posts
- Follow and unfollow users
- Newest-first community feed

## Tech stack
- Python 3.10+
- Django 5.x
- SQLite
- HTML5 and CSS3

## Setup
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations social
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/social/ .
Admin dashboard: http://127.0.0.1:8000/admin/ .

## Main URLs
- `/social/` – community feed
- `/social/register/` – create an account
- `/social/user/<username>/` – user profile
- `/social/post/create/` – create a post (POST)
- `/social/post/<id>/like/` – like or unlike a post
- `/social/post/<id>/comment/` – add a comment (POST)

## Note
This is an educational starter project. It does not include private messaging, image uploads, notifications or content moderation. Before deployment, set `DEBUG=False`, use a secure secret key, configure allowed hosts and HTTPS.

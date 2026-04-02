# ApexcifyTechnologys FullStack Task 2

A Django-based social app named Sapphire with user authentication, profile management, posts, comments, likes, and follow/unfollow functionality.

## Project Overview

This project is a small social platform built with Django.
Users can:

- Register and log in
- Create posts
- Like and unlike posts
- Comment on posts
- View user profiles
- Follow and unfollow other users
- Edit profile details (username and bio)

The app includes a styled frontend using Django templates, custom CSS, and JavaScript for AJAX-based likes/comments.

## Tech Stack

- Python
- Django
- SQLite (default database)
- HTML/CSS/JavaScript (Django templates + static files)

## Required Dependencies

Install the following dependency:

- Django==6.0.3

Notes:

- `sqlite3` is used as the database backend and is included with Python, so no extra install is needed.
- Frontend dependencies are loaded via CDN where applicable (for example, Google Fonts).

## Setup Instructions

1. Clone the repository:

```bash
git clone https://github.com/IbadTahir/ApexcifyTechnologys_FullStack_Task2.git
cd ApexcifyTechnologys_FullStack_Task2
```

2. Create and activate a virtual environment:

Windows PowerShell:

```powershell
python -m venv .venv
& ".venv\Scripts\Activate.ps1"
```

3. Install dependencies:

```bash
pip install Django==6.0.3
```

4. Apply migrations:

```bash
python manage.py migrate
```

5. Run the development server:

```bash
python manage.py runserver
```

6. Open in browser:

`http://127.0.0.1:8000/`

## Project Structure

- `config/` - Django project settings and root URL configuration
- `social/` - Main app (models, views, forms, URLs, templates, static files)
- `db.sqlite3` - Local SQLite database
- `manage.py` - Django management entry point

## Existing Ignore Rules

This repository already ignores Python virtual environment and cache files via `.gitignore`, including:

- `.venv/`
- `__pycache__/`

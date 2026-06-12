# Football Stars Catalog
# Django==4.2.30
Django project: a catalog of famous football players.

## Features

- Home page: `/`
- Player list: `/players/`
- Player detail: `/players/<id>/`
- Add player form: `/players/add/`
- Delete confirmation: `/players/<id>/delete/`
- Custom CSS in `static/css/style.css`

## Models

Models are in `players/models.py`.

- `Club`
- `Position`
- `Player`
- `PlayerProfile`

Relations:

- One-to-one: `Player` and `PlayerProfile`
- One-to-many: `Club` and `Player`
- Many-to-many: `Player` and `Position`

## Run

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_data
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

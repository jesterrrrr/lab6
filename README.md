# lab6

Запорожан Максим Олегович, группа 221141, вариант 3, лабораторная №6

## Файлы

- `static_page.py`, `static/` — средн. 3: статическая страница + CSS
- `bootstrap_page.py`, `templates/bootstrap.html` — средн. 5: страница с Bootstrap
- `jinja_page.py`, `templates/students.html` — средн. 9: шаблон Jinja2 с данными
- `auth_app.py`, `templates/login.html`, `templates/profile.html` — повыш. 3: авторизация пользователя
- `heroku_app.py`, `templates/heroku.html`, `Procfile`, `requirements.txt`, `runtime.txt` — повыш. 7: деплой на Heroku

## Запуск

```
python static_page.py
python bootstrap_page.py
python jinja_page.py
python auth_app.py
python heroku_app.py
```

Логины для `auth_app.py`: `admin` / `admin123`, `student` / `student123`.

Деплой на Heroku:

```
heroku login
heroku create
git push heroku main
heroku open
```

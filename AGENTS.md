# AGENTS.md

Стек: Python 3.14.11, Django 6.0.11, Gunicorn 24.1.1, PostgreSQL 18, psycopg2-binary 2.9.13,
WhiteNoise 6.12.0, Bootstrap 5.3.9, Bootswatch United 5.3.8.

Запуск: `docker compose up -d`, адрес http://localhost:8080 (ветка `lab7`, образ с тегом `0.0.7`).
Локальный запуск без Docker: без `DATABASE_URL` приложение использует SQLite.

Проверка: `python manage.py check`, `python manage.py makemigrations --check --dry-run`,
сценарий [docs/testing.md](docs/testing.md).

Структура: `config/` — настройки Django; `core/` — модели, представления, шаблоны и миграции;
`docs/` — документация и скриншоты; `docker-compose.yml` — сервисы `app`, `db`, `backup`, `restore`.

Правила:
- структуру базы меняют только новой миграцией, старые миграции не правят;
- опубликованные теги образов не перезаписывают;
- папку `backup` и пароли в репозиторий не добавляют;
- после изменения кода проходят сценарий `docs/testing.md`;
- ветки `labN` после слияния не удаляют;
- в интерфейсе используется Bootstrap 5.3.9 с темой Bootswatch United 5.3.8 и файлы из `core/static/core/vendor/`.

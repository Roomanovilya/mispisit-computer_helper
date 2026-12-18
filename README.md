# Computer Helper — система удалённой технической поддержки

Computer Helper — система удалённой технической поддержки для регистрации обращений о проблемах с компьютером или ПО, просмотра заявок и их обработки инженерами. \
В версии 0.0.3 данные хранятся в PostgreSQL, приложение и база работают как отдельные сервисы и поднимаются одной командой Docker Compose.

**Версия:** 0.0.3

## Стек
Python 3.14.11, Django 6.0.11, PostgreSQL 18, psycopg2-binary 2.9.13, Gunicorn и Docker

## Запуск

Репозиторий: https://github.com/Roomanovilya/mispisit-computer_helper \
Ветка: lab3 \
Pull Request: https://github.com/Roomanovilya/mispisit-computer_helper/pull/3 \
Образ: romanovilya/mispisit-computer_helper:0.0.3 \
Страница образа: https://hub.docker.com/r/romanovilya/mispisit-computer_helper/tags?name=0.0.3 

Запуск контейнера:
```text
git clone -b lab3 https://github.com/Roomanovilya/mispisit-computer_helper
cd mispisit-computer_helper
docker compose up -d
```

После запуска откройте в браузере http://localhost:8080.

## Реализованные страницы

- `/` — главная страница с версией 0.0.3.
- `/tickets` — список заявок из базы.
- `/tickets/new` — создание новой заявки.
- `/tickets/<id>` — карточка заявки.
- Ошибочный сценарий: при пустой теме, теме короче 5 символов или запросе несуществующей заявки выводится страница с ошибкой.

## Хранение данных

Заявки хранятся в PostgreSQL. Сервис `db` использует именованный том `dbdata`. \
Структура таблицы создаётся автоматически миграцией при старте приложения. \
После `docker compose down` и `docker compose up -d` записи сохраняются.

## Структура

- `Dockerfile` — сборка Docker-образа.
- `docker-compose.yml` — описание сервисов `app` и `db`, подключения к базе и тома `dbdata`.
- `requirements.txt` — зависимости приложения с зафиксированными версиями.
- `config/` — настройки Django-проекта, подключение к базе через `DATABASE_URL`, маршруты и WSGI-точка входа.
- `core/models.py` — модель заявки `Ticket`.
- `core/migrations/` — миграции схемы базы.
- `core/views.py` — обработчики страниц.
- `core/templates/core/` — HTML-шаблоны страниц.
- `manage.py` — служебная точка входа Django.

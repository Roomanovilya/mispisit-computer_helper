# Computer Helper — система удалённой технической поддержки

Computer Helper — система удалённой технической поддержки для регистрации обращений о проблемах с компьютером или ПО, просмотра заявок и их обработки инженерами. \
В версии 0.0.4 оформлен веб-интерфейс трёх функций: Bootstrap 5.3.9 с темой Bootswatch United 5.3.8, данные по-прежнему хранятся в PostgreSQL.

**Версия:** 0.0.4

## Стек
Python 3.14.11, Django 6.0.11, PostgreSQL 18, psycopg2-binary 2.9.13, WhiteNoise 6.12.0, Bootstrap 5.3.9, Bootswatch United 5.3.8, Gunicorn и Docker

## Запуск

Репозиторий: https://github.com/Roomanovilya/mispisit-computer_helper \
Ветка: lab4 \
Pull Request: https://github.com/Roomanovilya/mispisit-computer_helper/pull/4 \
Образ: [romanovilya/mispisit-computer_helper:0.0.4](https://hub.docker.com/r/romanovilya/mispisit-computer_helper/tags?name=0.0.4) 

Запуск контейнера:
```text
git clone -b lab4 https://github.com/Roomanovilya/mispisit-computer_helper
cd mispisit-computer_helper
docker compose up -d
```

После запуска откройте в браузере http://localhost:8080.

## Реализованные страницы

- `/` — главная страница: версия, статистика по заявкам и переходы к функциям.
- `/tickets` — список заявок из базы; для пустой базы предусмотрено отдельное состояние.
- `/tickets/new` — форма создания заявки с проверкой темы (не короче 5 символов).
- `/tickets/<id>` — карточка заявки с описанием, приоритетом, статусом и датой создания.
- `/tickets/999999` — страница отказа, если заявки с таким номером нет.

## Интерфейс

Интерфейс находится в том же Django-приложении и использует шаблоны Django. \
Оформление собрано на Bootstrap 5.3.9 с темой Bootswatch United 5.3.8; файлы библиотеки лежат в образе.

## Хранение данных

Заявки хранятся в PostgreSQL. Сервис `db` использует именованный том `dbdata`. \
Структура таблицы создаётся автоматически миграцией при старте приложения. \
После `docker compose down` и `docker compose up -d` записи сохраняются.

## Структура

- `Dockerfile` — сборка Docker-образа: зависимости, сборка статики, миграции и запуск Gunicorn.
- `docker-compose.yml` — сервисы `app` и `db`, подключение к базе и том `dbdata`.
- `requirements.txt` — зависимости приложения с зафиксированными версиями.
- `config/` — настройки Django-проекта, маршруты и WSGI-точка входа.
- `core/models.py` — модель заявки `Ticket`.
- `core/views.py` — обработчики страниц.
- `core/context_processors.py` — передаёт название и версию приложения во все шаблоны.
- `core/migrations/` — миграции схемы базы.
- `core/templates/core/` — HTML-шаблоны страниц.
- `core/static/core/vendor/` — Bootstrap 5.3.9 (JS) и Bootswatch United 5.3.8 (CSS).
- `manage.py` — служебная точка входа Django.

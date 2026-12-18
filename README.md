# Computer Helper — система удалённой технической поддержки

Computer Helper — система удалённой технической поддержки для регистрации обращений о проблемах с компьютером или ПО, просмотра заявок и их обработки инженерами. \
В версии 0.0.2 реализованы создание заявки, список заявок, карточка заявки и обработка ошибочного сценария. \
Данные хранятся в оперативной памяти и не сохраняются после перезапуска контейнера.

**Версия:** 0.0.2

## Стек
Python 3.14.11, Django 6.0.11, Gunicorn и Docker

## Запуск

Репозиторий: https://github.com/Roomanovilya/mispisit-computer_helper \
Ветка: lab2 \
Pull Request: https://github.com/Roomanovilya/mispisit-computer_helper/pull/2 \
Образ: https://hub.docker.com/r/romanovilya/mispisit-computer_helper/tags?name=0.0.2

Запуск контейнера:

```text
docker pull romanovilya/mispisit-computer_helper:0.0.2
docker run --rm -p 8080:8080 romanovilya/mispisit-computer_helper:0.0.2
```

После запуска откройте в браузере http://localhost:8080.

## Реализованные страницы

- `/` — главная страница.
- `/tickets` — список всех заявок.
- `/tickets/new` — создание новой заявки.
- `/tickets/<id>` — карточка конкретной заявки.
- Ошибочный сценарий: при пустой теме, теме короче 3 символов или запросе несуществующей заявки выводится страница с ошибкой.

## Структура

- `Dockerfile` — сборка Docker-образа.
- `requirements.txt` — зависимости приложения с зафиксированными версиями.
- `config/` — настройки Django-проекта, маршруты и WSGI-точка входа.
- `core/views.py` — обработчики страниц.
- `core/store.py` — хранение заявок в оперативной памяти.
- `core/templates/core/` — HTML-шаблоны страниц.
- `manage.py` — служебная точка входа Django.

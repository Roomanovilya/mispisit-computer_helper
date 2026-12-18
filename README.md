# Computer Helper — система удалённой технической поддержки

Computer Helper — система удалённой технической поддержки для регистрации обращений о проблемах с компьютером или ПО и обработки заявок инженерами.

**Версия:** 0.0.1

## Стек
Python 3.14.11, Django 6.0.11, Gunicorn и Docker

## Запуск

Репозиторий: https://github.com/Roomanovilya/mispisit-computer_helper \
Ветка: lab1 \
Pull Request: https://github.com/Roomanovilya/mispisit-computer_helper/pull/1 \
Образ: https://hub.docker.com/r/romanovilya/mispisit-computer_helper/tags?name=0.0.1

Запуск контейнера: 

```text
docker pull romanovilya/mispisit-computer_helper:0.0.1
docker run --rm -p 8080:8080 romanovilya/mispisit-computer_helper:0.0.1
```

После запуска откройте в браузере http://localhost:8080.

## Структура

- `Dockerfile` — сборка Docker-образа.
- `requirements.txt` — зависимости приложения с зафиксированными версиями.
- `config/` — настройки Django-проекта, маршруты и WSGI-точка входа.
- `core/` — приложение с первой страницей.
- `core/templates/core/index.html` — HTML-шаблон страницы.
- `manage.py` — служебная точка входа Django.

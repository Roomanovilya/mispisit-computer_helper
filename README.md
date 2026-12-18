# Computer Helper — система удалённой технической поддержки

Лабораторная работа №1 по дисциплине «Методы и средства проектирования
информационных систем». Проект: Django 6.1.4 + Gunicorn 27.0.1, контейнер
на базе `python:3.15.3-slim`, мультиархитектурный образ
(`linux/amd64`, `linux/arm64`).

## Запуск

Репозиторий: https://github.com/Roomanovilya/mispisit-lab1
Pull Request: https://github.com/Roomanovilya/mispisit-lab1/pull/1
Образ: https://hub.docker.com/r/romanovilya/mispisit-lab1

docker pull romanovilya/mispisit-lab1:0.0.1
docker run --rm -p 8080:8080 romanovilya/mispisit-lab1:0.0.1

После запуска открыть в браузере: http://localhost:8080


## Структура

- `Dockerfile` — сборка образа
- `requirements.txt` — зависимости (Django 6.1.4, Gunicorn 27.0.1)
- `config/` — настройки Django-проекта
- `core/` — приложение с первой страницей (`core/templates/core/index.html`)

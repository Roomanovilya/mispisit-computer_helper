# Computer Helper — система удалённой технической поддержки

Лабораторная работа №4 по дисциплине «Методы и средства проектирования
информационных систем». Версия `0.0.4`: оформленный веб-интерфейс трёх функций
работ №2–3 на Django Templates и Bootstrap 5.3.9. Данные
по-прежнему хранятся в PostgreSQL.

## Технологии

- Python 3.14.11
- Django 6.0.11
- Gunicorn 24.1.1
- PostgreSQL 18
- psycopg2-binary 2.9.13
- WhiteNoise 6.12.0
- Bootstrap 5.3.9

## Запуск

Репозиторий: https://github.com/Roomanovilya/mispisit-lab1
Ветка: lab4
Pull Request: https://github.com/Roomanovilya/mispisit-lab1/pull/4
Образ: romanovilya/mispisit-lab1:0.0.4

git clone -b lab4 https://github.com/Roomanovilya/mispisit-lab1
cd mispisit-lab1
docker compose up -d

После запуска открыть в браузере: http://localhost:8080

## Экраны версии 0.0.4

- `/` — главная: версия, статистика и переходы к функциям;
- `/tickets` — список заявок из базы (пустое состояние и таблица);
- `/tickets/new` — форма создания заявки с проверкой темы;
- `/tickets/<id>` — карточка заявки;
- `/tickets/999999` — страница отказа (заявки с таким номером нет).

## Структура

- `config/` — настройки Django
- `core/models.py` — модель заявки (ORM)
- `core/views.py` — обработчики трёх функций
- `core/templates/core/` — HTML-шаблоны страниц
- `core/static/core/vendor/` — Bootstrap 5.3.9 (CSS и JS), файлы лежат в образе
- `core/static/core/css/theme.css` — тёмно-голубая тема поверх Bootstrap
- `core/migrations/` — миграции схемы
- `docker-compose.yml` — приложение и база PostgreSQL

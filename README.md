# Task Manager

FastAPI приложение для управления задачами с асинхронной SQLAlchemy.

## Быстрый старт

```bash
# установка зависимостей
pip install -r requirements.txt

# запуск сервера
uvicorn app.main:app --reload
```

### Подключение к БД

Строка подключения задаётся в файле `.env`:

```
DB_URL=sqlite+aiosqlite:///myfile.db       # SQLite (файл myfile.db в корне проекта)
DB_URL=postgresql+asyncpg://user:pass@localhost:5432/dbname  # PostgreSQL
DB_ECHO=True        # логи SQL-запросов
```

По умолчанию — SQLite. Для смены БД отредактируй `.env` 

Открой `http://127.0.0.1:8000/`

Swagger: `http://127.0.0.1:8000/docs`

## Структура

```
app/
├── core/
│   ├── config.py       # настройки из .env
│   └── database.py     # движок, сессия, init_db
├── models/
│   └── item.py         # SQLAlchemy модель Tasks
├── schemas/
│   └── item.py         # Pydantic схемы
├── repositories/
│   └── item.py         # CRUD запросы к БД
├── routers/
│   ├── item.py         # API эндпоинты /tasks/
│   └── pages.py        # HTML страница
├── static/             # фронтенд (HTML + JS + CSS)
└── main.py             # точка входа
```

## API

| Метод | Путь | Описание |
|-------|------|----------|
| GET | `/tasks/` | Список задач |
| GET | `/tasks/{id}` | Задача по id |
| POST | `/tasks/` | Создать задачу |
| PATCH | `/tasks/{id}` | Обновить задачу |
| DELETE | `/tasks/{id}` | Удалить задачу |

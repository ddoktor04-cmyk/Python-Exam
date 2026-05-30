# Python Exam — SWAPI → SQL Server

Проєкт імпортує дані зі Star Wars API ([swapi.info](https://swapi.info/api)) до бази даних Microsoft SQL Server.

## Структура проєкту

```
Python-Exam/
├── start.py          # Головний файл із меню
├── src/
│   └── functions.py  # Підключення до БД, імпорт та перегляд даних
├── .env.example      # Приклад змінних середовища
├── requirements.txt  # Залежності
└── README.md
```

## Таблиці у БД

| Таблиця    | Поля                                              |
|------------|---------------------------------------------------|
| `films`    | id, title, episode_id, director, producer, release_date, opening_crawl |
| `people`   | id, name, height, mass, hair_color, birth_year, gender |
| `planets`  | id, name, climate, terrain, population            |
| `starships`| id, name, model, manufacturer, starship_class     |

## Встановлення

1. Створити та активувати віртуальне середовище:
   ```powershell
   python -m venv env
   .\env\Scripts\activate
   ```

2. Встановити залежності:
   ```powershell
   pip install -r requirements.txt
   ```

3. Скопіювати `.env.example` → `.env` і заповнити:
   ```powershell
   copy .env.example .env
   ```

## Запуск

```powershell
python start.py
```

## Вимоги

- Python 3.8+
- ODBC Driver 18 for SQL Server
- Microsoft SQL Server

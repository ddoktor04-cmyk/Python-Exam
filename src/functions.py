import pyodbc
import requests
import os
from dotenv import load_dotenv

load_dotenv()

# ─── ПІДКЛЮЧЕННЯ ─────────────────────────────────────────────────────────────

def get_connection():
    conn_str = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        f"SERVER={os.getenv('SERVER', '172.14.50.148')};"
        f"DATABASE={os.getenv('DATABASE', 'swapi_db')};"
        f"UID={os.getenv('DB_USERNAME', 'sa')};"
        f"PWD={os.getenv('DB_PASSWORD', 'P@ssw0rd2025!')};"
        "TrustServerCertificate=yes;"
    )
    return pyodbc.connect(conn_str)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='films' AND xtype='U')
        CREATE TABLE films (
            id            INT PRIMARY KEY,
            title         NVARCHAR(255),
            episode_id    INT,
            director      NVARCHAR(255),
            producer      NVARCHAR(500),
            release_date  NVARCHAR(20),
            opening_crawl NVARCHAR(MAX)
        )
    """)
    cursor.execute("""
        IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='people' AND xtype='U')
        CREATE TABLE people (
            id         INT PRIMARY KEY,
            name       NVARCHAR(255),
            height     NVARCHAR(20),
            mass       NVARCHAR(20),
            hair_color NVARCHAR(50),
            birth_year NVARCHAR(20),
            gender     NVARCHAR(20)
        )
    """)
    cursor.execute("""
        IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='planets' AND xtype='U')
        CREATE TABLE planets (
            id         INT PRIMARY KEY,
            name       NVARCHAR(255),
            climate    NVARCHAR(255),
            terrain    NVARCHAR(255),
            population NVARCHAR(50)
        )
    """)
    cursor.execute("""
        IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='starships' AND xtype='U')
        CREATE TABLE starships (
            id             INT PRIMARY KEY,
            name           NVARCHAR(255),
            model          NVARCHAR(255),
            manufacturer   NVARCHAR(255),
            starship_class NVARCHAR(100)
        )
    """)
    conn.commit()
    conn.close()


# ─── ІМПОРТ З API ────────────────────────────────────────────────────────────

def fetch_all(endpoint):
    url = f"https://swapi.info/api/{endpoint}/"
    data = requests.get(url, timeout=10).json()
    return data if isinstance(data, list) else data.get("results", [])

def get_id(url):
    return int(url.rstrip("/").split("/")[-1])


def import_films():
    conn = get_connection()
    cursor = conn.cursor()
    count = 0
    for f in fetch_all("films"):
        fid = get_id(f["url"])
        cursor.execute("""
            MERGE films AS t USING (SELECT ? AS id) AS s ON t.id = s.id
            WHEN MATCHED THEN UPDATE SET title=?, episode_id=?, director=?, producer=?, release_date=?, opening_crawl=?
            WHEN NOT MATCHED THEN INSERT (id,title,episode_id,director,producer,release_date,opening_crawl)
                                  VALUES (?,?,?,?,?,?,?);
        """, fid, f["title"],f["episode_id"],f["director"],f["producer"],f["release_date"],f["opening_crawl"],
             fid, f["title"],f["episode_id"],f["director"],f["producer"],f["release_date"],f["opening_crawl"])
        count += 1
    conn.commit()
    conn.close()
    print(f"Імпортовано фільмів: {count}")


def import_people():
    conn = get_connection()
    cursor = conn.cursor()
    count = 0
    for p in fetch_all("people"):
        pid = get_id(p["url"])
        cursor.execute("""
            MERGE people AS t USING (SELECT ? AS id) AS s ON t.id = s.id
            WHEN MATCHED THEN UPDATE SET name=?, height=?, mass=?, hair_color=?, birth_year=?, gender=?
            WHEN NOT MATCHED THEN INSERT (id,name,height,mass,hair_color,birth_year,gender)
                                  VALUES (?,?,?,?,?,?,?);
        """, pid, p["name"],p["height"],p["mass"],p["hair_color"],p["birth_year"],p["gender"],
             pid, p["name"],p["height"],p["mass"],p["hair_color"],p["birth_year"],p["gender"])
        count += 1
    conn.commit()
    conn.close()
    print(f"Імпортовано персонажів: {count}")


def import_planets():
    conn = get_connection()
    cursor = conn.cursor()
    count = 0
    for p in fetch_all("planets"):
        pid = get_id(p["url"])
        cursor.execute("""
            MERGE planets AS t USING (SELECT ? AS id) AS s ON t.id = s.id
            WHEN MATCHED THEN UPDATE SET name=?, climate=?, terrain=?, population=?
            WHEN NOT MATCHED THEN INSERT (id,name,climate,terrain,population)
                                  VALUES (?,?,?,?,?);
        """, pid, p["name"],p["climate"],p["terrain"],p["population"],
             pid, p["name"],p["climate"],p["terrain"],p["population"])
        count += 1
    conn.commit()
    conn.close()
    print(f"Імпортовано планет: {count}")


def import_starships():
    conn = get_connection()
    cursor = conn.cursor()
    count = 0
    for s in fetch_all("starships"):
        sid = get_id(s["url"])
        cursor.execute("""
            MERGE starships AS t USING (SELECT ? AS id) AS s ON t.id = s.id
            WHEN MATCHED THEN UPDATE SET name=?, model=?, manufacturer=?, starship_class=?
            WHEN NOT MATCHED THEN INSERT (id,name,model,manufacturer,starship_class)
                                  VALUES (?,?,?,?,?);
        """, sid, s["name"],s["model"],s["manufacturer"],s["starship_class"],
             sid, s["name"],s["model"],s["manufacturer"],s["starship_class"])
        count += 1
    conn.commit()
    conn.close()
    print(f"Імпортовано кораблів: {count}")


# ─── ПЕРЕГЛЯД ДАНИХ ──────────────────────────────────────────────────────────

def show_films():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, episode_id, title, director, release_date FROM films ORDER BY episode_id")
    rows = cursor.fetchall()
    conn.close()
    print(f"\n{'ID':<5} {'Еп':<4} {'Назва':<40} {'Режисер':<25} {'Дата'}")
    print("-" * 85)
    for r in rows:
        print(f"{r[0]:<5} {r[1]:<4} {r[2]:<40} {r[3]:<25} {r[4]}")
    print(f"\nЗаписів: {len(rows)}")


def show_people():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, gender, birth_year, height FROM people ORDER BY id")
    rows = cursor.fetchall()
    conn.close()
    print(f"\n{'ID':<5} {'Ім\'я':<30} {'Стать':<12} {'Рік':<12} {'Зріст'}")
    print("-" * 70)
    for r in rows:
        print(f"{r[0]:<5} {str(r[1]):<30} {str(r[2]):<12} {str(r[3]):<12} {r[4]}")
    print(f"\nЗаписів: {len(rows)}")


def show_planets():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, climate, terrain, population FROM planets ORDER BY id")
    rows = cursor.fetchall()
    conn.close()
    print(f"\n{'ID':<5} {'Назва':<25} {'Клімат':<20} {'Рельєф':<20} {'Населення'}")
    print("-" * 85)
    for r in rows:
        print(f"{r[0]:<5} {str(r[1]):<25} {str(r[2]):<20} {str(r[3]):<20} {r[4]}")
    print(f"\nЗаписів: {len(rows)}")


def show_starships():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, model, manufacturer, starship_class FROM starships ORDER BY id")
    rows = cursor.fetchall()
    conn.close()
    print(f"\n{'ID':<5} {'Назва':<25} {'Модель':<25} {'Виробник':<25} {'Клас'}")
    print("-" * 95)
    for r in rows:
        print(f"{r[0]:<5} {str(r[1]):<25} {str(r[2]):<25} {str(r[3]):<25} {r[4]}")
    print(f"\nЗаписів: {len(rows)}")

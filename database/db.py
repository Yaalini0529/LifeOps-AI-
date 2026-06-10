import sqlite3

conn = sqlite3.connect("lifeops.db", check_same_thread=False)
cursor = conn.cursor()

def init_db():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task_name TEXT,
        priority TEXT,
        deadline TEXT,
        status TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS habits (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        habit_name TEXT,
        completed INTEGER,
        date TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS goals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        goal_name TEXT,
        target INTEGER,
        progress INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS roadmaps (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        goal TEXT,
        goal_category TEXT,
        user_type TEXT,
        current_level TEXT,
        target_date TEXT,
        weekly_hours INTEGER,
        notes TEXT,
        resources TEXT,
        progress INTEGER DEFAULT 0,
        created_at TEXT
    )
    """)

    cursor.execute("PRAGMA table_info(roadmaps)")
    columns = [row[1] for row in cursor.fetchall()]
    if "resources" not in columns:
        cursor.execute("ALTER TABLE roadmaps ADD COLUMN resources TEXT")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS roadmap_phases (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        roadmap_id INTEGER,
        phase_name TEXT,
        description TEXT,
        duration_weeks INTEGER,
        progress INTEGER DEFAULT 0,
        status TEXT,
        resources TEXT DEFAULT '',
        FOREIGN KEY (roadmap_id) REFERENCES roadmaps(id)
    )
    """)

    cursor.execute("PRAGMA table_info(roadmap_phases)")
    columns = [row[1] for row in cursor.fetchall()]
    if "resources" not in columns:
        cursor.execute("ALTER TABLE roadmap_phases ADD COLUMN resources TEXT DEFAULT ''")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS roadmap_tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        phase_id INTEGER,
        task_name TEXT,
        completed INTEGER DEFAULT 0,
        deadline TEXT,
        FOREIGN KEY (phase_id) REFERENCES roadmap_phases(id)
    )
    """)

    conn.commit()
    return conn, cursor
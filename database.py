import sqlite3
from pathlib import Path

from config import DATABASE_PATH, DB_DIR


def get_connection():
    DB_DIR.mkdir(exist_ok=True, parents=True)
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    try:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT,
                age INTEGER,
                education TEXT,
                location TEXT,
                preferred_work_location TEXT,
                skills TEXT,
                experience_level TEXT,
                years_experience REAL,
                availability TEXT,
                interests TEXT,
                opportunity_preference TEXT,
                expected_income TEXT,
                work_type TEXT,
                profile_summary TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS skills (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE
            );

            CREATE TABLE IF NOT EXISTS opportunities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                category TEXT,
                organization TEXT,
                description TEXT,
                location TEXT,
                remote_available INTEGER DEFAULT 0,
                required_skills TEXT,
                preferred_skills TEXT,
                minimum_experience INTEGER,
                education_requirement TEXT,
                availability TEXT,
                income_range TEXT,
                eligibility TEXT,
                benefits TEXT,
                application_deadline TEXT,
                contact_info TEXT,
                work_type TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS user_skills (
                user_id INTEGER,
                skill TEXT,
                PRIMARY KEY(user_id, skill)
            );

            CREATE TABLE IF NOT EXISTS matches (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                opportunity_id INTEGER,
                score REAL,
                skill_score REAL,
                semantic_score REAL,
                location_score REAL,
                experience_score REAL,
                availability_score REAL,
                interest_score REAL,
                matched_skills TEXT,
                missing_skills TEXT,
                reasons TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS saved_opportunities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                opportunity_id INTEGER,
                saved_at TEXT DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(user_id, opportunity_id)
            );

            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                opportunity_id INTEGER,
                status TEXT DEFAULT 'Applied',
                applied_at TEXT DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(user_id, opportunity_id)
            );

            CREATE TABLE IF NOT EXISTS notifications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                message TEXT,
                is_read INTEGER DEFAULT 0,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS skill_gap_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                skill TEXT,
                gap_level REAL,
                reason TEXT,
                recommendation TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            );
            """
        )
        conn.commit()
    finally:
        conn.close()


def fetch_one(query, params=()):
    conn = get_connection()
    try:
        cur = conn.execute(query, params)
        row = cur.fetchone()
        return dict(row) if row else None
    finally:
        conn.close()


def fetch_all(query, params=()):
    conn = get_connection()
    try:
        cur = conn.execute(query, params)
        return [dict(row) for row in cur.fetchall()]
    finally:
        conn.close()


def execute(query, params=()):
    conn = get_connection()
    try:
        cur = conn.execute(query, params)
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()

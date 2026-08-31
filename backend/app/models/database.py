import sqlite3
from backend.app.config import settings

def get_db():
    conn = sqlite3.connect(settings.DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS sessions (
        session_id TEXT PRIMARY KEY,
        persona_id TEXT,
        track TEXT,
        candidate_experience TEXT,
        pre_confidence_score INTEGER,
        status TEXT DEFAULT 'in_progress',
        current_question_index INTEGER DEFAULT 0,
        turns_json TEXT DEFAULT '[]',
        evaluation_json TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        completed_at TIMESTAMP
    )
    ''')
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS user_feedback (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id TEXT UNIQUE,
        post_confidence_score INTEGER,
        nps_rating INTEGER,
        qualitative_feedback TEXT,
        would_recommend INTEGER,
        submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    conn.commit()
    conn.close()

init_db()

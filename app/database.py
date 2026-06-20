import sqlite3
import os

DB_NAME = "career_advisor.db"


def init_db():
    """Initialize database dengan schema terbaru"""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Check if table exists
    cursor.execute("""
        SELECT name FROM sqlite_master
        WHERE type='table' AND name='consultations'
    """)

    table_exists = cursor.fetchone() is not None

    if table_exists:
        # Check if match_score column exists
        cursor.execute("PRAGMA table_info(consultations)")
        columns = [row[1] for row in cursor.fetchall()]

        if 'match_score' not in columns:
            print("[DB] Migrating database schema...")
            # Drop old table dan buat yang baru
            cursor.execute("DROP TABLE consultations")
            conn.commit()
            table_exists = False

    # Create table if not exists
    if not table_exists:
        print("[DB] Creating consultations table...")
        cursor.execute("""
        CREATE TABLE consultations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            major TEXT,
            skills TEXT,
            interest TEXT,
            goal TEXT,
            careers TEXT,
            skill_gap TEXT,
            match_score TEXT,
            roadmap TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)
        conn.commit()
        print("[DB] Table created successfully")

    conn.close()


# ==========================================
# Simpan Riwayat Konsultasi
# ==========================================

def save_consultation(
    major,
    skills,
    interest,
    goal,
    careers,
    skill_gap,
    match_score,
    roadmap
):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO consultations (

        major,
        skills,
        interest,
        goal,

        careers,
        skill_gap,
        match_score,
        roadmap

    )

    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (

        major,
        skills,
        interest,
        goal,

        careers,
        skill_gap,
        match_score,
        roadmap

    ))

    conn.commit()
    conn.close()


# ==========================================
# Ambil Semua Riwayat
# ==========================================

def get_history():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM consultations
    ORDER BY id DESC
    """)

    history = cursor.fetchall()

    conn.close()

    return history


# ==========================================
# Ambil Detail Berdasarkan ID
# ==========================================

def get_consultation_by_id(id):

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM consultations
    WHERE id = ?
    """, (id,))

    data = cursor.fetchone()

    conn.close()

    return data
import sqlite3
from datetime import datetime
from typing import List
from .rules.base_rule import Issue

class Database:
    def __init__(self, db_path: str):
        db_path = db_path.replace('sqlite:///', '')
        self.conn = sqlite3.connect(db_path)
        self._create_tables()

    def _create_tables(self):
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                file_path TEXT NOT NULL,
                timestamp TEXT NOT NULL
            )
        ''')
        self.conn.execute('''
            CREATE TABLE IF NOT EXISTS issues (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                analysis_id INTEGER,
                rule TEXT,
                message TEXT,
                line INTEGER,
                severity TEXT,
                FOREIGN KEY(analysis_id) REFERENCES analyses(id)
            )
        ''')
        self.conn.commit()

    def save_analysis(self, file_path: str, issues: List[Issue]):
        cursor = self.conn.cursor()
        timestamp = datetime.now().isoformat()
        cursor.execute('INSERT INTO analyses (file_path, timestamp) VALUES (?, ?)', (file_path, timestamp))
        analysis_id = cursor.lastrowid
        for issue in issues:
            cursor.execute('INSERT INTO issues (analysis_id, rule, message, line, severity) VALUES (?, ?, ?, ?, ?)',
                           (analysis_id, issue.rule_name, issue.message, issue.line, issue.severity))
        self.conn.commit()

    def close(self):
        self.conn.close()
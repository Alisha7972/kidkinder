import os
import sys
import sqlite3

# --- Make sure Django project is on Python path ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # This is kidkinder/
PROJECT_ROOT = os.path.dirname(BASE_DIR)  # This is C:\kidkinder
sys.path.append(PROJECT_ROOT)

# --- Setup Django ---
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'kidkinder.settings')
import django
django.setup()

from django.conf import settings

# --- Use Django's DB ---
DB_PATH = settings.DATABASES['default']['NAME']
print(f"📂 Using Django database: {DB_PATH}")

# --- Create Table ---
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS Team2 (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    bio TEXT,
    image TEXT
);
''')

conn.commit()
conn.close()
print("✅ Team2 table created (if not existed)")

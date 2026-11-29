"""Create an empty local CyberCheck database without sample accounts or activity."""
from pathlib import Path
import sqlite3

root = Path(__file__).resolve().parent
with sqlite3.connect(root / "cybercheck.db") as connection:
    connection.executescript((root / "schema.sql").read_text())
print("CyberCheck database is ready.")

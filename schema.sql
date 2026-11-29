CREATE TABLE IF NOT EXISTS users (
id INTEGER PRIMARY KEY,
username TEXT,
hash TEXT);

CREATE TABLE IF NOT EXISTS activity (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    tool TEXT,
    created_at TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

"""Intentionally insecure sample (SecureFlow test target). Do not use in production."""
import sqlite3
import subprocess
import yaml


def get_user(db: sqlite3.Connection, name: str):
    cur = db.cursor()
    # SQL injection: user input concatenated into the query (CWE-89).
    cur.execute(f"SELECT * FROM users WHERE name = '{name}'")
    return cur.fetchall()


def load_config(text: str):
    # Unsafe deserialization: yaml.load without SafeLoader runs arbitrary code (CWE-502).
    return yaml.safe_load(text)


def ping(host: str) -> int:
    # OS command injection: unsanitized input to the shell (CWE-78).
    return subprocess.call("ping -c 1 " + host, shell=True)

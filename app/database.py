import os
import psycopg
from psycopg.rows import dict_row


def get_db_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        dbname=os.getenv("DB_NAME", "taskflow"),
        user=os.getenv("DB_USER", "taskflow_user"),
        password=os.getenv("DB_PASSWORD", "taskflow_password"),
        port=os.getenv("DB_PORT", "5432"),
        row_factory=dict_row
    )

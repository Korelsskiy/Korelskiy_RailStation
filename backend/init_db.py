from pathlib import Path
import os
import re

import pyodbc
from dotenv import load_dotenv

load_dotenv()

ROOT = Path(__file__).resolve().parents[1]
DATABASE_DIR = ROOT / "database"

DB_SERVER = os.getenv("DB_SERVER", "localhost,1433")
DB_NAME = os.getenv("DB_NAME", "KazanskyStationDB")
DB_USER = os.getenv("DB_USER", "sa")
DB_PASSWORD = os.getenv("DB_PASSWORD", "YourStrong!Passw0rd")
DB_DRIVER = os.getenv("DB_DRIVER", "ODBC Driver 18 for SQL Server")
DB_TRUST_CERT = os.getenv("DB_TRUST_CERT", "yes")
DB_ENCRYPT = os.getenv("DB_ENCRYPT", "yes")


def connect(database: str = "master"):
    return pyodbc.connect(
        "DRIVER={" + DB_DRIVER + "};"
        f"SERVER={DB_SERVER};"
        f"DATABASE={database};"
        f"UID={DB_USER};"
        f"PWD={DB_PASSWORD};"
        f"TrustServerCertificate={DB_TRUST_CERT};"
        f"Encrypt={DB_ENCRYPT};",
        autocommit=True,
    )


def execute_sql_file(cursor, file_path: Path) -> None:
    sql = file_path.read_text(encoding="utf-8")
    batches = re.split(r"^\s*GO\s*$", sql, flags=re.IGNORECASE | re.MULTILINE)
    for batch in batches:
        statement = batch.strip()
        if statement:
            cursor.execute(statement)


def main() -> None:
    print(f"Подключение к SQL Server: {DB_SERVER}")
    with connect("master") as connection:
        cursor = connection.cursor()
        execute_sql_file(cursor, DATABASE_DIR / "schema.sql")
        execute_sql_file(cursor, DATABASE_DIR / "seed.sql")

    print(f"Готово: база {DB_NAME} создана и заполнена демонстрационными карточками.")


if __name__ == "__main__":
    main()

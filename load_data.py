from pathlib import Path

from app_model.db import connect_database
from app_model.records import count_records, load_csv
from app_model.schema import create_user_table
from app_model.users import migrate_users_file

DATA_FOLDER = Path(__file__).parent / "DATA"


def ensure_database_ready():
    conn = connect_database()
    create_user_table(conn)

    csv_file = DATA_FOLDER / "raw.csv"
    loaded_rows = None
    if csv_file.exists() and count_records(conn) == 0:
        load_csv(conn, csv_file)
        loaded_rows = count_records(conn)

    moved = migrate_users_file(conn, DATA_FOLDER / "users.txt")
    conn.close()
    return loaded_rows, moved


if __name__ == "__main__":
    loaded_rows, moved = ensure_database_ready()
    if loaded_rows is not None:
        print(f"Loaded {loaded_rows} rows into the records table.")
    elif not (DATA_FOLDER / "raw.csv").exists():
        print("DATA/raw.csv not found - run fetch_data.py first.")
    print(f"Moved {moved} user(s) from users.txt into the users table.")
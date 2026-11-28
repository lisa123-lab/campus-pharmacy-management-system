
import sqlite3
from pathlib import Path
from contextlib import contextmanager


class PharmacyDatabase:

    def __init__(self, database_path="data/pharmacy.db"):

        self.database_path = Path(database_path)

        self.database_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

    def connect(self):

        connection = sqlite3.connect(self.database_path)

        connection.row_factory = sqlite3.Row

        connection.execute("PRAGMA foreign_keys = ON")

        return connection

    
    @contextmanager
    def managed_connection(self):

        connection = self.connect()

        try:
            yield connection

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()


    def create_tables(self):

        schema_path = Path(__file__).parent / "schema.sql"

        with open(schema_path, "r", encoding="utf-8") as file:
            schema = file.read()

        connection = self.connect()

        try:
            connection.executescript(schema)
            connection.commit()

        finally:
            connection.close()

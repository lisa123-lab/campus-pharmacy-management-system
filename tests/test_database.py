
from database.db import PharmacyDatabase


def test_database_creation():

    database = PharmacyDatabase("data/test_pharmacy.db")

    # Create database tables
    database.create_tables()

    # Test managed connection
    with database.managed_connection() as connection:

        cursor = connection.cursor()

        # Verify all six tables exist
        cursor.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name NOT LIKE 'sqlite_%'
            ORDER BY name
        """)

        tables = [row["name"] for row in cursor.fetchall()]

        expected_tables = [
            "authorised_prescribers",
            "branches",
            "medicines",
            "prescription_lines",
            "prescriptions",
            "stock"
        ]

        assert tables == expected_tables

        # Verify foreign key enforcement
        cursor.execute("PRAGMA foreign_keys")
        foreign_keys_enabled = cursor.fetchone()[0]

        assert foreign_keys_enabled == 1

        # Verify named column access
        cursor.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name = 'medicines'
        """)

        result = cursor.fetchone()

        assert result["name"] == "medicines"

    print("Database creation successful.")
    print("All six tables were verified.")
    print("Foreign key enforcement is enabled.")
    print("Managed database connection works.")


if __name__ == "__main__":
    test_database_creation()

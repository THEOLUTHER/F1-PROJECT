
import sqlite3


class Database:

    def __init__(self):
        self.connection = sqlite3.connect(
            "f1_management.db",
            check_same_thread=False
        )

        self.connection.row_factory = sqlite3.Row
        self.connection.execute("PRAGMA foreign_keys = ON")

        self.create_tables()

    def create_tables(self):
        cursor = self.connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS teams (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS drivers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                team_id INTEGER NOT NULL,
                name TEXT NOT NULL,
                number INTEGER NOT NULL,
                points INTEGER DEFAULT 0,
                FOREIGN KEY (team_id) REFERENCES teams(id),
                UNIQUE(team_id, number)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS cars (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                team_id INTEGER NOT NULL,
                model TEXT NOT NULL,
                FOREIGN KEY (team_id) REFERENCES teams(id)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS components (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                car_id INTEGER NOT NULL,
                name TEXT NOT NULL,
                condition TEXT NOT NULL,
                FOREIGN KEY (car_id) REFERENCES cars(id),
                UNIQUE(car_id, name)
            )
        """)

        self.connection.commit()

    def add_team(self, name):
        cursor = self.connection.cursor()

        cursor.execute(
            "INSERT INTO teams (name) VALUES (?)",
            (name,)
        )

        self.connection.commit()
        return cursor.lastrowid

    def add_driver(self, team_id, name, number):
        cursor = self.connection.cursor()

        cursor.execute(
            """INSERT INTO drivers (team_id, name, number)
               VALUES (?, ?, ?)""",
            (team_id, name, number)
        )

        self.connection.commit()
        return cursor.lastrowid

    def add_car(self, team_id, model):
        cursor = self.connection.cursor()

        cursor.execute(
            "INSERT INTO cars (team_id, model) VALUES (?, ?)",
            (team_id, model)
        )

        self.connection.commit()
        return cursor.lastrowid

    def add_component(self, car_id, name, condition):
        cursor = self.connection.cursor()

        cursor.execute(
            """INSERT INTO components (car_id, name, condition)
               VALUES (?, ?, ?)""",
            (car_id, name, condition)
        )

        self.connection.commit()
        return cursor.lastrowid

    def get_teams(self):
        cursor = self.connection.cursor()
        cursor.execute("SELECT * FROM teams")

        return [dict(row) for row in cursor.fetchall()]

    def get_drivers(self, team_id):
        cursor = self.connection.cursor()

        cursor.execute(
            "SELECT * FROM drivers WHERE team_id = ?",
            (team_id,)
        )

        return [dict(row) for row in cursor.fetchall()]

    def get_cars(self, team_id):
        cursor = self.connection.cursor()

        cursor.execute(
            "SELECT * FROM cars WHERE team_id = ?",
            (team_id,)
        )

        return [dict(row) for row in cursor.fetchall()]

    def get_components(self, car_id):
        cursor = self.connection.cursor()

        cursor.execute(
            "SELECT * FROM components WHERE car_id = ?",
            (car_id,)
        )

        return [dict(row) for row in cursor.fetchall()]

    def update_driver_points(self, driver_id, points):
        if points < 0:
            raise ValueError("Points cannot be negative.")

        cursor = self.connection.cursor()

        cursor.execute(
            """UPDATE drivers
               SET points = points + ?
               WHERE id = ?""",
            (points, driver_id)
        )

        self.connection.commit()

    def update_component_condition(self, component_id, condition):
        if condition not in ["Good", "Damaged"]:
            raise ValueError("Invalid component condition.")

        cursor = self.connection.cursor()

        cursor.execute(
            """UPDATE components
               SET condition = ?
               WHERE id = ?""",
            (condition, component_id)
        )

        self.connection.commit()

    def close(self):
        self.connection.close()


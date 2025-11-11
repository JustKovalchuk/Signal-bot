import sqlite3

DB_path = "data/DataBase.db"


def open_db():
    return open_custom_db(DB_path)


def open_custom_db(path):
    try:
        connection = sqlite3.connect(path, check_same_thread=False)
        return connection
    except sqlite3.Error as error:
        print("Error open DB:", error)
        return None

db_connection = open_db()


def get_connection():
    return db_connection

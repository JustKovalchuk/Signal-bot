import sqlite3

from db_connector.db_modul import get_connection

from pandas import read_sql_query

from my_debuger import debug_error


class CurrenciesModel:
    __tablename__ = "currencies"

    @staticmethod
    def get_all_in_use():
        currencies = []

        try:
            sql_query = f"""SELECT * FROM {CurrenciesModel.__tablename__};"""
            connection = get_connection()
            df = read_sql_query(sql_query, connection)

            for i in df.index:
                if df["is_in_use"][i] == 1:
                    symbol = df['symbol'][i]
                    exchange = df['exchange'][i]
                    currencies.append((symbol, exchange))
        except sqlite3.Error as e:
            debug_error(e, "Error get_currencies")

        return currencies

    @staticmethod
    def create_table():
        connection = get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                f"""CREATE TABLE IF NOT EXISTS {CurrenciesModel.__tablename__}
                    (id INTEGER PRIMARY KEY AUTOINCREMENT, 
                    symbol TEXT, 
                    exchange TEXT, 
                    puncts REAL, 
                    is_in_use INTEGER DEFAULT 1
                );""")
            connection.commit()
        except sqlite3.Error as error:
            print(f"Error can't create table {CurrenciesModel.__tablename__}: ", error)
    
    @staticmethod
    def seed_currencies(data: dict):

        currencies = data.get("currencies", [])

        if not currencies:
            print("⚠️ No currencies found in JSON.")
            return

        connection = get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(f"SELECT COUNT(*) FROM {CurrenciesModel.__tablename__}")
            count = cursor.fetchone()[0]

            if count == 0:
                for item in currencies:
                    cursor.execute(
                        f"""
                        INSERT INTO {CurrenciesModel.__tablename__}
                        (symbol, exchange, puncts, is_in_use)
                        VALUES (?, ?, ?, ?)
                        """,
                        (
                            item["symbol"],
                            item["exchange"],
                            item["puncts"],
                            item["is_in_use"],
                        ),
                    )
                connection.commit()
                print(f"✅ Inserted {len(currencies)} currencies.")
            else:
                print("ℹ️ Currencies already seeded, skipping.")
        except sqlite3.Error as e:
            debug_error(e, "Error seed currencies")

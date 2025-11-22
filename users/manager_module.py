import sqlite3

from db_connector.db_modul import get_connection

from users.user import GenericUser, User
from users.user_status_type import ManagerStatusType

from postback_api.models.account_model import Account

from my_debuger import debug_error, debug_info


class ManagerUser(GenericUser):
    __tablename__ = "managers"

    def __init__(self, id, full_name, tag):
        super().__init__(id, full_name, tag)

        self.status = ManagerStatusType.none_manager_status.value
        self.do = "none"

        if not self.load_user():
            self.add_user(id, full_name, tag)
            self.load_user()

    def add_user(self, id, full_name, tag):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute(f'''INSERT INTO {ManagerUser.__tablename__} (id, status, do, language) VALUES (?, ?, ?, ?)''',
                       (self.id, self.status, self.do, self.language))
        connection.commit()

    def load_user(self):
        user_data = self.find_user_with_id(self.id)

        if user_data is None:
            return False

        self.id = user_data["id"]
        self.status = user_data["status"]
        self.do = user_data["do"]
        self.language = user_data["language"]

        return True

    @staticmethod
    def find_user_with_id(id):
        cursor = get_connection().cursor()
        cursor.execute(f"SELECT id, status, do, language FROM {ManagerUser.__tablename__} WHERE id = ?", (id,))
        existing_user = cursor.fetchone()

        if existing_user is None:
            return None

        user_dict = {
            "id": existing_user[0],
            "status": existing_user[1],
            "do": existing_user[2],
            "language": existing_user[3],
        }

        return user_dict

    def set_language(self, new_language):
        connection = get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(f"UPDATE {ManagerUser.__tablename__} SET language = ? WHERE id = ?", (new_language, self.id))
            connection.commit()
            self.language = new_language
        except sqlite3.Error as error:
            debug_error(error, f"Error set language manager {self.id}")

    def set_do(self, do):
        connection = get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(f"UPDATE {ManagerUser.__tablename__} SET do = ? WHERE id = ?", (do, self.id))
            connection.commit()
            self.do = do
        except sqlite3.Error as error:
            debug_error(error, f"Error updating manager's 'do'")

    def set_status(self, status: ManagerStatusType):
        connection = get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(f"UPDATE {ManagerUser.__tablename__} SET status = ? WHERE id = ?", (status.value, self.id))
            connection.commit()
            self.status = status.value
        except sqlite3.Error as error:
            debug_error(error, f"Error updating manager's 'status'")

    def get_do_account_number(self):
        user = User(self.do, None, None)
        account = Account.get_by_id(user.account_id)
        return account.id, account.type, user

    def has_status(self, status: ManagerStatusType):
        return self.status == status.value
    
    @staticmethod
    def create_table():
        connection = get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(f"""
                            CREATE TABLE IF NOT EXISTS {ManagerUser.__tablename__} (
                                id INTEGER PRIMARY KEY, do TEXT, status TEXT, language TEXT
                            )
                        """)
            connection.commit()
        except sqlite3.Error as error:
            print(f"Error create_managers_table: ", error)

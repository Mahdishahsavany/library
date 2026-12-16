import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

class Person:
    def connect(self):
        self.connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )
        self.cursor = self.connection.cursor()

    def disconnect(self):
        self.cursor.close()
        self.connection.close()

    def save(self, name, family):
        self.connect()
        self.cursor.execute("""INSERT INTO library.person (person.name, person.family)
                               VALUES (%s, %s)""",
                            [name, family])
        self.connection.commit()
        self.disconnect()

    def edit(self, id, name, family):
        self.connect()
        self.cursor.execute("""UPDATE library.person
                               SET person.name=%s,
                                   person.family=%s
                               WHERE person.id = %s""",
                            [name, family, id])
        self.connection.commit()
        self.disconnect()

    def remove(self, id):
        self.connect()
        self.cursor.execute("""DELETE
                               FROM library.person
                               WHERE person.id = %s""",
                            [id])
        self.connection.commit()
        self.disconnect()

    def find_all(self):
        self.connect()
        self.cursor.execute("""SELECT *
                               FROM library.person
                               ORDER BY person.family""")
        person_list = self.cursor.fetchall()
        self.disconnect()
        return person_list if person_list else None

    def find_by_keyword(self, keyword):
        self.connect()
        keyword = f"%{keyword}%"
        self.cursor.execute("""SELECT *
                               FROM library.person
                               WHERE CAST(person.id AS CHAR) LIKE %s
                                  OR person.name LIKE %s
                                  OR person.family LIKE %s
                               ORDER BY person.family""",
                            [keyword, keyword, keyword])
        person_list = self.cursor.fetchall()
        self.disconnect()
        return person_list if person_list else None

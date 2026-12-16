import mysql.connector
import os
from dotenv import load_dotenv

class Borrow:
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

    def save(self, p_id, b_id, b_date, r_date):
        self.connect()
        self.cursor.execute(
            """INSERT INTO library.borrow (borrow.person_id, borrow.book_id, borrow.borrow_date, borrow.return_date)
               VALUES (%s, %s, %s, %s)""",
            [p_id, b_id, b_date, r_date])
        self.connection.commit()
        self.disconnect()

    def edit(self, id, p_id, b_id, b_date, r_date):
        self.connect()
        self.cursor.execute(
            """UPDATE library.borrow
               SET borrow.person_id=%s,
                   borrow.book_id=%s,
                   borrow.borrow_date=%s,
                   borrow.return_date=%s
               WHERE borrow.id = %s""",
            [p_id, b_id, b_date, r_date, id])
        self.connection.commit()
        self.disconnect()

    def remove(self, id):
        self.connect()
        self.cursor.execute("""DELETE
                               FROM library.borrow
                               WHERE borrow.id = %s""",
                            [id])
        self.connection.commit()
        self.disconnect()

    def find_all(self):
        self.connect()

        self.cursor.execute("""
                            SELECT borrow.id,
                                   CONCAT(person.name, ' ', person.family),
                                   book.name,
                                   borrow.borrow_date,
                                   borrow.return_date
                            FROM library.borrow
                                     JOIN library.person ON borrow.person_id = person.id
                                     JOIN library.book ON borrow.book_id = book.id
                            ORDER BY borrow.borrow_date
                            """)

        borrow_list = self.cursor.fetchall()
        self.disconnect()

        return borrow_list if borrow_list else None

    def find_by_keyword(self, keyword):
        self.connect()

        keyword = f"%{keyword}%"

        self.cursor.execute("""
                            SELECT borrow.id,
                                   CONCAT(person.name, ' ', person.family),
                                   book.name,
                                   borrow.borrow_date,
                                   borrow.return_date
                            FROM library.borrow
                                     JOIN library.person ON borrow.person_id = person.id
                                     JOIN library.book ON borrow.book_id = book.id
                            WHERE CAST(borrow.id AS CHAR) LIKE %s
                               OR person.name LIKE %s
                               OR person.family LIKE %s
                               OR CONCAT(person.name, ' ', person.family) LIKE %s
                               OR book.name LIKE %s
                               OR CAST(borrow.borrow_date AS CHAR) LIKE %s
                               OR CAST(borrow.return_date AS CHAR) LIKE %s
                            ORDER BY borrow.borrow_date
                            """, [keyword] * 7)

        borrow_list = self.cursor.fetchall()
        self.disconnect()

        return borrow_list if borrow_list else None

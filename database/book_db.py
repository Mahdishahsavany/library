import mysql.connector
import os
from dotenv import load_dotenv

class Book:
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

    def save(self, name, writer):
        self.connect()
        self.cursor.execute("""INSERT INTO library.book (book.name, book.writer)
                               VALUES (%s, %s)""",
                            [name, writer])
        self.connection.commit()
        self.disconnect()

    def edit(self, id, name, writer):
        self.connect()
        self.cursor.execute("""UPDATE library.book
                               SET book.name=%s,
                                   book.writer=%s
                               WHERE book.id = %s""",
                            [name, writer, id])
        self.connection.commit()
        self.disconnect()

    def remove(self, id):
        self.connect()
        self.cursor.execute("""DELETE
                               FROM library.book
                               WHERE book.id = %s""",
                            [id])
        self.connection.commit()
        self.disconnect()

    def find_all(self):
        self.connect()
        self.cursor.execute("""SELECT *
                               FROM library.book
                               ORDER BY book.writer""")
        book_list = self.cursor.fetchall()
        self.disconnect()
        return book_list if book_list else None

    def find_by_keyword(self, keyword):
        self.connect()
        keyword = f"%{keyword}%"

        self.cursor.execute("""SELECT *
                               FROM library.book
                               WHERE CAST(book.id AS CHAR) LIKE %s
                                  OR book.name LIKE %s
                                  OR book.writer LIKE %s
                               ORDER BY book.writer""",
                            [keyword, keyword, keyword])

        book_list = self.cursor.fetchall()
        self.disconnect()
        return book_list if book_list else None

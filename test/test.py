from view.components import *

# ------------------------------------------------------------------------------------------
# test class text and label

# win = Tk()
# win.geometry("300x300")
#
# name = TextAndLabel(win, "name", 20, 20, 50)
# Button(win, text="test", command=lambda: print(name.variable.get())).place(x=20, y=50)
#
# win.mainloop()
# ------------------------------------------------------------------------------------------
# test class table
#
# def person_select(row):
#     print(row)
#
# win = Tk()
# win.geometry("500x500")
#
# Table(win,
#       [("aaaaa", "bbbbbbb", "1234567890"), ("sssssss", "pppppppppp", "1234561230")],
#       ["name", "family", "national_id"],
#       [60, 100, 100],
#       100,
#       50,
#       person_select)
#
#
# win.mainloop()
# ------------------------------------------------------------------------------------------
# test person_db

from database.person_db import Person

person_test = Person()

# person_test.save("Mahdi", "Shahsavany")

# person_test.edit(2, "Ali", "Alipour")

# person_test.remove(2)

# print(person_test.find_all())

# print(person_test.find_by_keyword("1"))
# print(person_test.find_by_keyword("mahdi"))
# print(person_test.find_by_keyword("shahsavany"))
# ------------------------------------------------------------------------------------------
# test book_db

# from database.book_db import Book

# book_test = Book()

# book_test.save("asarmorakab", "daren hardy")

# book_test.edit(2, "zendagy", "raha")

# book_test.remove(2)

# print(book_test.find_all())

# print(book_test.find_by_keyword("1"))
# print(book_test.find_by_keyword("daren"))
# print(book_test.find_by_keyword("life"))
# ------------------------------------------------------------------------------------------
# test borrow db

# from database.borrow_db import Borrow
# from datetime import datetime, timedelta

# borrow_test = Borrow()
# borrow_time = datetime.now()

# borrow_test.save("3", "3", borrow_time, borrow_time + timedelta(days=10))

# borrow_test.edit(4, "4", "3", borrow_time, borrow_time + timedelta(days=8))

# borrow_test.remove(2)

# print(borrow_test.find_all())

# print(borrow_test.find_by_keyword("1"))
# print(borrow_test.find_by_keyword("mahdi"))
# print(borrow_test.find_by_keyword("happy"))
# print(borrow_test.find_by_keyword("2026-12-26"))
# ------------------------------------------------------------------------------------------
# test validator
# from controller.validator import name_validator, family_validator, writer_validator
#
# print(name_validator("مهدی"))
# print(name_validator("1234"))
# print(family_validator("شاهسونی"))
# print(family_validator("shah14"))
# print(writer_validator("پروین"))
# print(writer_validator("پروین_"))
# ------------------------------------------------------------------------------------------
# test person_controller
# from controller.person_controller import save, edit, remove, find_all, find_by_keyword

# print(save("mahdi", "sadeghi"))
# print(save("1234", "sadeghi"))

# print(edit("4", "Raha", "Zibai"))
# print(edit("4", "Raha", "1245"))

# print(remove(7))
# print(remove("6"))
# print(remove("lc"))

# print(find_all())

# print(find_by_keyword(1))
# print(find_by_keyword("mahdi"))
# print(find_by_keyword("Morad"))
# print(find_by_keyword(12345))
# ------------------------------------------------------------------------------------------
# test book_controller
# from controller.book_controller import save, edit, remove, find_all, find_by_keyword

# print(save("fast", "layla"))
# print(save("1234", "layla"))

# print(edit("6", "happy", "parvin alipour"))
# print(edit("4", "Raha", "1245"))

# print(remove(6))
# print(remove("5"))
# print(remove("lc"))

# print(find_all())

# print(find_by_keyword(1))
# print(find_by_keyword("mahdi"))
# print(find_by_keyword("life"))
# print(find_by_keyword(12345))
# ------------------------------------------------------------------------------------------
# test borrw_controller

from controller.borrow_controller import save, edit, remove, find_all, find_by_keyword
# from datetime import datetime, timedelta
# borrow_time = datetime.now()

# print(save("4", "4", borrow_time, borrow_time + timedelta(days=10)))

# print(edit("4", "4", "4", borrow_time, borrow_time + timedelta(days=8)))

# print(remove("3"))
# print(remove("lc"))

# print(find_all())

# print(find_by_keyword(1))
# print(find_by_keyword("mahdi"))
# print(find_by_keyword("happy"))
# print(find_by_keyword("2026-12-16"))
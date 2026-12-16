from controller.validator import name_validator, writer_validator
from database.book_db import Book

def save(name, writer):
    try:
        if name_validator(name) and writer_validator(writer):
            da = Book()
            da.save(name, writer)
            return True, "Saved"
        else:
            return False, "Error : Invalid Data"
    except Exception as e:
        return False, f"Error : {e}"

def edit(id, name, writer):
    try:
        if name_validator(name) and writer_validator(writer):
            da = Book()
            da.edit(id, name, writer)
            return True, "Edited"
        else:
            return False, "Error : Invalid Data"
    except Exception as e:
        return False, f"Error : {e}"

def remove(id):
    try:
        da = Book()
        da.remove(id)
        return True, "Removed"
    except Exception as e:
        return False, f"Error : {e}"

def find_all():
    try:
        da = Book()
        return True, da.find_all()
    except Exception as e:
        return False, f"Error : {e}"

def find_by_keyword(keyword):
    try:
        da = Book()
        return True, da.find_by_keyword(keyword)
    except Exception as e:
        return False, f"Error : {e}"
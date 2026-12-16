from controller.validator import name_validator, family_validator
from database.person_db import Person

def save(name, family):
    try:
        if name_validator(name) and family_validator(family):
            da = Person()
            da.save(name, family)
            return True, "Saved"
        else:
            return False, "Error : Invalid Data"
    except Exception as e:
        return False, f"Error : {e}"

def edit(id, name, family):
    try:
        if name_validator(name) and family_validator(family):
            da = Person()
            da.edit(id, name, family)
            return True, "Edited"
        else:
            return False, "Error : Invalid Data"
    except Exception as e:
        return False, f"Error : {e}"

def remove(id):
    try:
        da = Person()
        da.remove(id)
        return True, "Removed"
    except Exception as e:
        return False, f"Error : {e}"

def find_all():
    try:
        da = Person()
        return True, da.find_all()
    except Exception as e:
        return False, f"Error : {e}"

def find_by_keyword(keyword):
    try:
        da = Person()
        return True, da.find_by_keyword(keyword)
    except Exception as e:
        return False, f"Error : {e}"
from database.borrow_db import Borrow

def save(p_id, b_id, b_date, r_date):
    try:
         da = Borrow()
         da.save(p_id, b_id, b_date, r_date)
         return True, "Saved"
    except Exception as e:
        return False, f"Error : {e}"

def edit(id, p_id, b_id, b_date, r_date):
    try:
        da = Borrow()
        da.edit(id, p_id, b_id, b_date, r_date)
        return True, "Edited"
    except Exception as e:
        return False, f"Error : {e}"

def remove(id):
    try:
        da = Borrow()
        da.remove(id)
        return True, "Removed"
    except Exception as e:
        return False, f"Error : {e}"

def find_all():
    try:
        da = Borrow()
        return True, da.find_all()
    except Exception as e:
        return False, f"Error : {e}"

def find_by_keyword(keyword):
    try:
        da = Borrow()
        return True, da.find_by_keyword(keyword)
    except Exception as e:
        return False, f"Error : {e}"
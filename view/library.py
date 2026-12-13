from view.components import *

def person_select(event):
    pass

def book_select(event):
    pass

def p_save_click():
    pass

def p_edit_click():
    pass

def p_remove_click():
    pass

def b_save_click():
    pass

def b_edit_click():
    pass

def b_remove_click():
    pass

def borrow_click():
    pass

win = Tk()
win.title("Library")
win.geometry("800x600")

# Person
Label(win, text="Person Info", font=("Arial", 16)).place(x=20, y=10)
p_id = TextAndLabel(win, "Id", 20, 50)
p_name = TextAndLabel(win, "Name", 20, 85)
p_family = TextAndLabel(win, "Family", 20, 120)

p_table = Table(win,
                None,
                ["id", "name", "family"],
                [60, 100, 100],
                20,
                150,
                person_select)

Button(win, text="SavePerson", width=10, command=p_save_click).place(x=20, y=400)
Button(win, text="EditPerson", width=10, command=p_edit_click).place(x=110, y=400)
Button(win, text="RemovePerson", width=10, command=p_remove_click).place(x=200, y=400)

# Book
Label(win, text="Book Info", font=("Arial", 16)).place(x=500, y=10)
b_id = TextAndLabel(win, "Id", 500, 50)
b_name = TextAndLabel(win, "Name", 500, 85)
b_writer = TextAndLabel(win, "writer", 500, 120)

b_table = Table(win,
                None,
                ["id", "name", "writer"],
                [60, 100, 100],
                500,
                150,
                book_select)

Button(win, text="SaveBook", width=10, command=b_save_click).place(x=500, y=400)
Button(win, text="EditBook", width=10, command=b_edit_click).place(x=590, y=400)
Button(win, text="RemoveBook", width=10, command=b_remove_click).place(x=680, y=400)

Button(win,
       text="Borrow",
       width=10,
       height=2,
       bg="lightgreen",
       font=("Arial", 16),
       command=borrow_click).place(x=330, y=450)

win.mainloop()
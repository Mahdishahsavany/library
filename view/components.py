from tkinter import *
import tkinter.ttk as ttk

# Text And Label
class TextAndLabel:
    def __init__(self, master, text, x, y, distance=80):
        Label(master, text=text).place(x=x, y=y)
        self.variable = StringVar()
        Entry(master, textvariable=self.variable).place(x=x + distance, y=y)

# Table
class Table:
    def select(self, event):
        selected = self.table.item(self.table.focus())["values"]
        self.click(selected)

    def __init__(self, master, data_list, headings, widths, x, y, click):
        self.click = click
        columns = list(range(len(headings)))

        self.table = ttk.Treeview(master, columns=columns, show="headings")

        for col in columns:
            self.table.heading(col, text=headings[col])
            self.table.column(col, width=widths[col])

        if data_list:
            for data in data_list:
                self.table.insert("", "end", values=data)

        self.table.bind("<ButtonRelease>", self.select)
        self.table.bind("<KeyRelease>", self.select)

        self.table.place(x=x, y=y)
from tkinter import *
from datetime import date

root = Tk()
root.title("Getting started with widgets")
root.geometry("400x300")

lbl = Label(text = "Hey There!", fg = "white", bg = "#2997DB", height = 1 , width = 300)


name_lbl = Label(text = "Full Name", bg ="#C0FC0A")
name_entry = Entry()


def display():
    name = name_entry.get()

    global message
    message = "Welcome to the Appplication!, \nTodays date is :"
    greet = "Hello" + name + "\n"

    text_box.insert(END,greet)
    text_box.insert(END,message)
    text_box.insert(END, str(date.today()))

text_box = Text(height = 3)

btn = Button(text = "Begin", command = display, height = 1, bg = "#C0FC0A", fg = "white" )

lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

root.mainloop()
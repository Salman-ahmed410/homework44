from tkinter import *

root = Tk()
root.title("homework")
root.geometry("640x480")

laBL = Label(text="hi",fg="white",bg="black")
NBL = Label(text="name?",fg="white",bg="black")
Nentry = Entry()

def output():
    name = Nentry.get()
    
    global Message
    greet="hi " + name
    Message =" "

    textbox.insert(END, Message)
    textbox.insert(END,greet)

textbox = Text(root, height=15, width=50)

btn = Button(root, text="submit", command=output,bg="green", fg="white")

laBL.pack()
NBL.pack()
Nentry.pack()
btn.pack()
textbox.pack()
root.mainloop()
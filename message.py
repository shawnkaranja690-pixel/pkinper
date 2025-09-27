from tkinter import *
window=Tk()
window.title("event handler")
window.geometry("400x400")
def message():
    messagebox.showwarning(window,"hello world")
button=Button(window,text="virus detected",command=message)
button.place(x=38, y=30)
window.mainloop()
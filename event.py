from tkinter import *
window=Tk()
window.title("event handler")
window.geometry("400x400")
def key_press(event):
    print(event.char)
window.blind("<Key>,key_press")
def button_handler(event):
    print("the button was clicked");
button-Button(text="click me")
button.pack()
button.blind("<Button-1".button_handler)
window.mainloop()
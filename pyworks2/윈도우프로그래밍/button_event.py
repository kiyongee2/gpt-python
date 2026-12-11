
from tkinter import *

root = Tk()
root.title("Button Event")

def on_button_click(n):
    print(f"Button {n} clicked")

n = 1
for r in range(3):
    for c in range(3):
        Button(root, text=str(n), width=5, height=2, 
        command=lambda n=n: on_button_click(n)) \
        .grid(row=r, column=c, padx=5, pady=5)
        n += 1

root.mainloop()
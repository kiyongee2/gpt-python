from tkinter import *

root = Tk()
root.title("My Window")
root.geometry("260x80+100+100")

Button(root, text="왼쪽").pack(side=LEFT, padx=5)
Button(root, text="오른쪽").pack(side=RIGHT, padx=5)

root.mainloop()
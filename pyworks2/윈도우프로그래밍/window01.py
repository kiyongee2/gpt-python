from tkinter import *   

root = Tk()
root.title("My Window")
root.geometry("400x300")

Label(root, text="안녕하세요!", font=("Arial", 10)).pack()
Button(root, text="닫기", command=root.destroy).pack()

root.mainloop()
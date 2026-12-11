from tkinter import *

# 카운터 프로그램을 위한 GUI 애플리케이션

def increase():
    global count
    count += 1
    label.config(text=str(count))

def decrease():
    global count
    count -= 1
    label.config(text=str(count))

root = Tk()
root.title("Counter")
root.geometry("200x100")

root.update_idletasks()
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
window_width = 200
window_height = 100
x = (screen_width - window_width) // 2
y = (screen_height - window_height) // 2
root.geometry(f"{window_width}x{window_height}+{x}+{y}")

root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)

count = 0
label = Label(root, text=str(count))
label.grid(row=0, column=0, columnspan=2, pady=10)

Button(root, text="증가", command=increase).grid(row=1, column=0, padx=10, pady=10)
Button(root, text="감소", command=decrease).grid(row=1, column=1, padx=10, pady=10)

root.mainloop()

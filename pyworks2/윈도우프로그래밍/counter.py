from tkinter import *

# 카운터 프로그램을 위한 GUI 애플리케이션

# "Increase" 버튼을 클릭하면 숫자가 1씩 증가함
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

count = 0
label = Label(root, text=str(count))
label.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

Button(root, text="증가", command=increase) \
  .grid(row=1, column=0, padx=10, pady=10)
Button(root, text="감소", command=decrease) \
  .grid(row=1, column=1, padx=10, pady=10)

root.mainloop()
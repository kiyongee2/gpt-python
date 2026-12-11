
from tkinter import *

# 결과 라벨에 인사 메시지를 표시함
def greet():
    name = entry.get()
    result_label.config(text=f"안녕, {name}!")

root = Tk()
root.title("Greeting")

# 이름 입력을 위한 위젯 생성
entry = Entry(root)
entry.pack(padx=20, pady=10)

# 인사 버튼과 결과 라벨을 위한 위젯 생성
Button(root, text="인사하기", command=greet).pack()
result_label = Label(root, text="")  # 결과를 표시할 라벨
result_label.pack(padx=20, pady=10)

root.mainloop()
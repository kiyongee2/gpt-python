from tkinter import *

dic = {
    "CPU": "중앙처리장치",
    "RAM": "주기억장치",
    "변수": "데이터를 저장하는 메모리 공간",
    "함수": "특정 작업을 수행하는 코드의 집합"
}


def search_word(event=None):
    word = entry.get().strip()
    if not word:
        result_label.config(text="검색할 단어를 입력하세요.")
        return

    key = word.upper()
    if key in dic:
        result_label.config(text=f"{word} : {dic[key]}")
    else:
        result_label.config(text=f"{word} : 사전에 없는 단어입니다.")


root = Tk()
root.title("컴퓨터 용어사전")
root.geometry("400x220")

root.update_idletasks()
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
window_width = 400
window_height = 220
x = (screen_width - window_width) // 2
y = (screen_height - window_height) // 2
root.geometry(f"{window_width}x{window_height}+{x}+{y}")

title_label = Label(root, text="♠ 컴퓨터 용어사전 ♠", font=("맑은 고딕", 16, "bold"))
title_label.pack(pady=15)

entry = Entry(root, width=30)
entry.pack(pady=5)
entry.bind("<Return>", search_word)

search_button = Button(root, text="검색", width=10, command=search_word)
search_button.pack(pady=5)

result_label = Label(root, text="", font=("맑은 고딕", 11), wraplength=360)
result_label.pack(pady=15)

entry.focus()
root.mainloop()

"""표준 라이브러리로 실행하는 단위 변환기."""

import math
import tkinter as tk
from tkinter import messagebox, ttk


# 각 단위를 해당 종류의 기준 단위로 바꾸는 비율
UNITS = {
    "길이": {
        "밀리미터 (mm)": 0.001,
        "센티미터 (cm)": 0.01,
        "미터 (m)": 1,
        "킬로미터 (km)": 1000,
        "인치 (in)": 0.0254,
        "피트 (ft)": 0.3048,
        "마일 (mi)": 1609.344,
    },
    "무게": {
        "밀리그램 (mg)": 0.000001,
        "그램 (g)": 0.001,
        "킬로그램 (kg)": 1,
        "톤 (t)": 1000,
        "온스 (oz)": 0.028349523125,
        "파운드 (lb)": 0.45359237,
    },
    "넓이": {
        "제곱센티미터 (cm²)": 0.0001,
        "제곱미터 (m²)": 1,
        "제곱킬로미터 (km²)": 1000000,
        "평": 400 / 121,
        "에이커 (acre)": 4046.8564224,
    },
    "부피": {
        "밀리리터 (mL)": 0.001,
        "리터 (L)": 1,
        "세제곱미터 (m³)": 1000,
        "미국 갤런 (gal)": 3.785411784,
    },
    "온도": {
        "섭씨 (°C)": None,
        "화씨 (°F)": None,
        "켈빈 (K)": None,
    },
}


def convert(value, category, from_unit, to_unit):
    """주어진 값을 같은 종류의 다른 단위로 변환한다."""
    if category == "온도":
        if from_unit == "화씨 (°F)":
            celsius = (value - 32) * 5 / 9
        elif from_unit == "켈빈 (K)":
            celsius = value - 273.15
        else:
            celsius = value

        if to_unit == "화씨 (°F)":
            return celsius * 9 / 5 + 32
        if to_unit == "켈빈 (K)":
            return celsius + 273.15
        return celsius

    return value * UNITS[category][from_unit] / UNITS[category][to_unit]


class ConverterApp:
    def __init__(self, root):
        self.root = root
        root.title("단위 변환기")
        root.resizable(False, False)

        self.category = tk.StringVar(value="길이")
        self.value = tk.StringVar()
        self.from_unit = tk.StringVar()
        self.to_unit = tk.StringVar()
        self.result = tk.StringVar(value="변환 결과가 여기에 표시됩니다.")
        for variable in (self.value, self.from_unit, self.to_unit):
            variable.trace_add("write", self.clear_result)

        frame = ttk.Frame(root, padding=20)
        frame.grid(sticky="nsew")
        ttk.Label(frame, text="단위 변환기", font=("맑은 고딕", 18, "bold")).grid(
            row=0, column=0, columnspan=3, pady=(0, 15)
        )

        ttk.Label(frame, text="종류").grid(row=1, column=0, sticky="w", pady=5)
        category_box = ttk.Combobox(
            frame, textvariable=self.category, values=list(UNITS), state="readonly"
        )
        category_box.grid(row=1, column=1, columnspan=2, sticky="ew", pady=5)
        category_box.bind("<<ComboboxSelected>>", self.update_units)

        ttk.Label(frame, text="값").grid(row=2, column=0, sticky="w", pady=5)
        entry = ttk.Entry(frame, textvariable=self.value)
        entry.grid(row=2, column=1, columnspan=2, sticky="ew", pady=5)
        entry.bind("<Return>", self.show_result)

        ttk.Label(frame, text="변환 전").grid(row=3, column=0, sticky="w", pady=5)
        self.from_box = ttk.Combobox(frame, textvariable=self.from_unit, state="readonly")
        self.from_box.grid(row=3, column=1, columnspan=2, sticky="ew", pady=5)

        ttk.Label(frame, text="변환 후").grid(row=4, column=0, sticky="w", pady=5)
        self.to_box = ttk.Combobox(frame, textvariable=self.to_unit, state="readonly")
        self.to_box.grid(row=4, column=1, columnspan=2, sticky="ew", pady=5)

        ttk.Button(frame, text="단위 바꾸기", command=self.swap_units).grid(
            row=5, column=1, sticky="ew", padx=(0, 5), pady=10
        )
        ttk.Button(frame, text="변환", command=self.show_result).grid(
            row=5, column=2, sticky="ew", pady=10
        )
        ttk.Label(frame, textvariable=self.result, wraplength=320).grid(
            row=6, column=0, columnspan=3, sticky="w", pady=(5, 0)
        )
        frame.columnconfigure(1, weight=1)
        frame.columnconfigure(2, weight=1)
        self.update_units()
        entry.focus()

    def update_units(self, event=None):
        units = list(UNITS[self.category.get()])
        self.from_box["values"] = units
        self.to_box["values"] = units
        self.from_unit.set(units[0])
        self.to_unit.set(units[1])

    def swap_units(self):
        from_unit, to_unit = self.from_unit.get(), self.to_unit.get()
        self.from_unit.set(to_unit)
        self.to_unit.set(from_unit)

    def clear_result(self, *args):
        self.result.set("변환 결과가 여기에 표시됩니다.")

    def show_result(self, event=None):
        try:
            value = float(self.value.get().strip())
        except ValueError:
            messagebox.showerror("입력 오류", "변환할 숫자를 입력해 주세요.", parent=self.root)
            return

        if not math.isfinite(value):
            messagebox.showerror("입력 오류", "유한한 숫자를 입력해 주세요.", parent=self.root)
            return

        result = convert(value, self.category.get(), self.from_unit.get(), self.to_unit.get())
        if not math.isfinite(result):
            messagebox.showerror("변환 오류", "결과가 너무 큽니다. 더 작은 숫자를 입력해 주세요.", parent=self.root)
            return
        self.result.set(f"{value:g} {self.from_unit.get()} = {result:.10g} {self.to_unit.get()}")


if __name__ == "__main__":
    root = tk.Tk()
    ConverterApp(root)
    root.mainloop()

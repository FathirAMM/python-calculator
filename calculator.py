"""Simple GUI calculator built with Tkinter.

Run:  python calculator.py
Keys: digits and + - * / % ( ) . work from the keyboard,
      Enter = result, Backspace = delete, Escape = clear.
"""
import tkinter as tk

from calc_engine import Calculator

BUTTONS = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "%", "+"],
    ["(", ")", "⌫", "="],
]


class CalculatorApp:
    def __init__(self, root):
        self.calc = Calculator()
        self.display = tk.StringVar(value="0")

        root.title("Simple Calculator")
        root.configure(background="light green")
        root.resizable(False, False)

        entry = tk.Entry(root, textvariable=self.display, font=("Arial", 18),
                         justify="right", state="readonly", readonlybackground="white")
        entry.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=6, pady=6, ipady=6)

        for r, row in enumerate(BUTTONS, start=1):
            for c, key in enumerate(row):
                tk.Button(root, text=key, width=5, height=2, font=("Arial", 12),
                          bg="#f08080" if key in "=⌫" else "#ffcccb",
                          command=lambda k=key: self.on_key(k)).grid(row=r, column=c, padx=2, pady=2)
        tk.Button(root, text="Clear", height=2, font=("Arial", 12), bg="#f08080",
                  command=lambda: self.on_key("C")).grid(row=6, column=0, columnspan=4,
                                                        sticky="nsew", padx=2, pady=2)

        root.bind("<Key>", self.on_keyboard)
        root.bind("<Return>", lambda e: self.on_key("="))
        root.bind("<BackSpace>", lambda e: self.on_key("⌫"))
        root.bind("<Escape>", lambda e: self.on_key("C"))

    def on_key(self, key):
        if key == "=":
            text = self.calc.equals()
        elif key == "⌫":
            text = self.calc.backspace()
        elif key == "C":
            text = self.calc.clear()
        else:
            text = self.calc.press(key)
        self.display.set(text or "0")

    def on_keyboard(self, event):
        if event.char and event.char in "0123456789+-*/%().":
            self.on_key(event.char)


if __name__ == "__main__":
    root = tk.Tk()
    CalculatorApp(root)
    root.mainloop()

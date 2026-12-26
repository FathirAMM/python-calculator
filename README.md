# Python calculator

A small desktop calculator made with Tkinter.

## Run it

You only need Python 3 (Tkinter comes with it on Windows and macOS; on Ubuntu run `sudo apt install python3-tk`).

```bash
python calculator.py
```

## What it does

- Buttons for 0–9, `+ - * / %`, brackets and a decimal point.
- Keyboard works too: type the sum, press **Enter** for the result, **Backspace** to delete, **Esc** to clear.
- Typing a number after `=` starts a new sum; typing an operator carries on from the result.
- Clear messages for mistakes, such as dividing by zero.

## Safe by design

The first version used Python's `eval()`, which runs any code typed into the box.
`calc_engine.py` now reads the sum itself and only accepts numbers and maths symbols.

## Tests

```bash
python -m unittest discover -s tests
```

## Files

| File | What it is |
| --- | --- |
| `calculator.py` | The window and buttons |
| `calc_engine.py` | The maths, with no GUI, so it can be tested |
| `tests/` | Unit tests |

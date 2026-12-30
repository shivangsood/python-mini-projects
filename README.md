# Python Mini Projects

Two small command-line Python programs I built for my first-year ELC activity at Thapar,
while learning Git, GitHub, Stack Overflow and AI assistants.

## 1. Number Guessing Game (`guess_game/`)

The computer picks a number from 1 to 20 and you guess until you get it.
It tells you "too high" or "too low" and ignores anything that isn't a whole number.

```
python guess_game/guess_game.py
```

## 2. Marks Manager (`marks_manager/`)

Stores a student's name, roll number and marks in three subjects. It prints a table
with total, percentage and grade, and shows the topper. Data can be saved to and
loaded from a CSV file.

```
cd marks_manager
python marks_manager.py
```

On some systems the command is `python3` instead of `python`.

## What I learned

- `input()` always returns text, so numbers need `int()` before comparing
- Values read from a CSV file are text too
- Keep generated data files out of Git with `.gitignore`

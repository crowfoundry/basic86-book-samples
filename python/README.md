# BASIC_86: the Python book's programs on your own computer

Every program, task and answer from the book *Pia, Edgar and the ZM-801*,
ready to run with real Python, plus `zm801.py`, the ZM-801's own library,
so the drawing programs work at home too. The console examples are checked against CPython. Deliberate mistakes
remain in their own folder; error wording can differ between Python versions.

> **Ask first.** Installing programming tools changes the computer. Ask the
> grown-up whose computer it is, and do it together the first time.

## 1. Install Python

The chapter "Real Python on your own computer" at the back of the book
shows every step. In short:

- **Mac:** download the installer from https://www.python.org/downloads/ and
  run it.
- **Linux:** Python is usually there already; `python3 --version` tells you.
- **Windows:** install the Python install manager from the Microsoft Store
  or https://www.python.org/downloads/. The first launch may download a Python
  runtime. Follow https://docs.python.org/3/using/windows.html if a command
  is unavailable.

Check that it worked in a terminal: `python3 --version` (Windows:
`py --version`).

## 2. Get this folder

These files are the `python` folder of the BASIC_86 samples repository.
Press the green **Code** button and choose **Download ZIP**, unpack it and
open its `python` folder. Or, with `git`:

```text
git clone https://github.com/crowfoundry/basic86-book-samples.git
cd basic86-book-samples/python
```

## 3. Run a program

| Folder | What is in it | How to run one |
|:-------|:--------------|:---------------|
| `zm801.py` | The ZM-801's library | (used by the drawing programs) |
| `examples/` | Every program in the book that runs | `python3 examples/ch04_ex1.py` |
| `mistakes/` | The programs with a mistake on purpose | `python3 mistakes/ch03_ex2.py` |
| `tasks/` | The 48 task files, with what they must print | `python3 tasks/02_club_badge.py` |
| `answers/` | The answers from the back of the book | `python3 answers/02_club_badge.py` |
| `inputs/` | The input for every program that reads some | see below |

Run the programs from this folder. For a program that imports `zm801`, use
module mode, for example `python3 -m examples.ch18_ex1`. This puts the
folder containing `zm801.py` on the module path. For a drawing task use
`python3 -m tasks.22_first_picture` with the matching filename stem. `ch04_ex1`
means chapter 4, program 1: the same name the ZM-801 gives it. A number
missing from `examples/` is in `mistakes/`. Drawing programs open a window
that plays their pictures (it needs Python's `tkinter`, which the
python.org installers include).

A program that reads input gets it from its file in `inputs/`. On a Mac or
Linux:

```text
python3 tasks/41_careful_till.py < inputs/41_careful_till.txt
```

In Windows PowerShell:

```text
Get-Content inputs\41_careful_till.txt | py tasks\41_careful_till.py
```

There is no TEST button at home: compare what your program prints with the
EXPECT lines at the top of the task file, and peek in `answers/` only when
you are really stuck.

## For grown-ups

`check/check.py` runs every example and answer and compares the output with
the book; the repository's GitHub workflow runs it on Linux, macOS and
Windows. This folder holds only the book's code samples, never the book's
text. It is generated from the book's sources, and changes made here by
hand are overwritten.

Licence: see [LICENSE](../LICENSE).

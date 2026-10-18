# BASIC_86: the book's programs in real Rust

Every program, task and answer from the book *BASIC_86 Coding Academy*,
ready to run with the real Rust on your own computer. Everything here was
run with the official Rust compiler and prints exactly what the ZM-801
printed in the book.

The programs of the Python book, *Pia, Edgar and the ZM-801*, are in the
[`python`](python/) folder, with their own README.

> **Ask first.** Installing programming tools changes the computer. Ask the
> grown-up whose computer it is, and do it together the first time.

## 1. Install Rust

You need macOS, Linux or Windows, an internet connection and about 2 GB of
free space. The chapter "Real Rust on your own computer" at the back of the
book shows every step. In short:

- **Mac:** open Terminal and run `xcode-select --install`, then
  `curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh`
  and press Enter for the standard installation.
- **Linux:** install a C linker and `curl` (Ubuntu, Debian, Mint:
  `sudo apt install build-essential curl`; Fedora: `sudo dnf install gcc curl`),
  then run the same `curl … | sh` line as on a Mac.
- **Windows:** download `rustup-init.exe` from https://rustup.rs and run it.
  Say yes to the Visual Studio Build Tools. Or: `winget install Rustlang.Rustup`.

Open a new terminal and check that it worked:

```text
rustc --version
cargo --version
```

## 2. Get this folder

Press the green **Code** button and choose **Download ZIP**, then unpack it.
Or, with `git`:

```text
git clone https://github.com/crowfoundry/basic86-rust-book.git
cd basic86-rust-book
```

## 3. Run a program

| Folder | What is in it | How to run one |
|:-------|:--------------|:---------------|
| `examples/` | Every program in the book that runs | `cargo run --example ch02_ex1` |
| `mistakes/` | The programs with a mistake on purpose | `rustc --edition 2024 mistakes/ch06_ex3.rs` |
| `tasks/` | The 48 task files, with what they must print | `cargo run --bin task_02_club_badge` |
| `answers/` | The answers from the back of the book | `cargo run --bin answer_02_club_badge` |
| `inputs/` | The input for every program that reads some | see below |

`ch02_ex1` means chapter 2, program 1: the same name the ZM-801 gives it.
Tasks are numbered in the order the book meets them. Programs with a
mistake on purpose keep their numbers, so a number missing from
`examples/` is in `mistakes/`. Real Rust refuses those too, except two:
`ch38_ex3` compiles and then waits for its own lock forever (Ctrl+C stops
it), and `ch39_ex1` runs, because real Rust knows `.to_string()`. The first
time, cargo builds everything, which takes a minute.

A program that reads input gets it from its file in `inputs/` (named after
the task or the example). On a Mac or Linux:

```text
cargo run --bin task_34_shop_till < inputs/34_shop_till.txt
```

In Windows PowerShell:

```text
Get-Content inputs\34_shop_till.txt | cargo run --bin task_34_shop_till
```

There is no TEST button at home: compare what your program prints with the
EXPECT lines at the top of the task file. Change the task file in your
editor until it prints the same, and peek in `answers/` only when you are
really stuck.

## For grown-ups

`check/check.py` runs every example and answer and compares the output with
the book; the GitHub workflow in `.github/` runs it on Linux, macOS and
Windows. This folder holds only the book's code samples, never the book's
text. It is generated from the book's sources, and changes made here by
hand are overwritten.

Licence: see [LICENSE](LICENSE).

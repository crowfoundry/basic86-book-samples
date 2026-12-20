# BASIC_86 Coding Academy

**Read a story. Predict what a program will do. Change one thing and find out.**

Welcome to Room 14. These are the programs from CrowFoundry’s illustrated coding adventures. Each course has 48 challenges, with a starting point and a worked solution. You can try the first lessons in a browser without a student account.

[Explore BASIC_86](https://crowfoundry.com/basic86/) · [Open the academy](https://basic86.crowfoundry.com/) · [For teachers](https://crowfoundry.com/basic86/schools/) · [Download all examples](https://github.com/crowfoundry/basic86-book-samples/archive/refs/heads/main.zip)

## Pick a story

| Course | A first experiment | Explore | Files |
| --- | --- | --- | --- |
| **Python** · Pia and Edgar | Give a cat its face, one line at a time. Then try pictures, a maze and the Game of Life. | [Watch the demo](https://crowfoundry.com/basic86/python/) · [Try Python](https://basic86.crowfoundry.com/course/python/en/) | [Guide](python/) · [Chapter index](python/INDEX.md) |
| **Rust** · Oskar and Laura | Make the ZM-801 smile. Follow a biscuit countdown into loops, ownership and threads. | [Watch the demo](https://crowfoundry.com/basic86/rust/) · [Try Rust](https://basic86.crowfoundry.com/course/rust/en/) | [Guide](rust/) · [Chapter index](rust/INDEX.md) |
| **ESP32** · Emil and Nora | Make an LED blink, read sensors and build a small instrument for the Night of Inventions. | [Watch the demo](https://crowfoundry.com/basic86/esp32/) · [Try the workbench](https://basic86.crowfoundry.com/course/microcontrollers/en/) | [Guide](esp32/) · [Chapter index](esp32/INDEX.md) |

## Start with the cat

The ears, paws and tail are ready. What belongs between the parentheses on the second line?

```text
   /\_/\
  (     )
   >   <
  /     \   )
 ( |   | )_/
  (_)-(_)
```

1. Open [Edgar’s starter](python/tasks/01_edgars_alien.py). Replace three spaces with `o.o` and put `^` immediately below the dot.
2. Run the file again. If a whisker moved, count the spaces between the quotation marks.
3. [Compare your solution](python/answers/01_edgars_alien.py). Can you make the cat wink without moving its nose?

## Read a picture as a grid

### Rust · Can the computer smile?

The screen has two empty rows. The pair of vertical bars on each side must stay in the same columns.

```text
 .---------------.
 | .-----------. |
 | |           | |
 | |           | |
 | '-----------' |
 |  ZM-801   [*] |
 '---------------'
[ = = = = = = = = ]
[ = = ======= = = ]
```

Open the [Rust starter](rust/tasks/01_draw_zm801.rs). In the third row, replace spaces with two `o` characters. Leave three spaces before, between and after the eyes. Centre a smile below them. If a bar moves, check whether you added a character without removing a space. [See the worked answer](rust/answers/01_draw_zm801.rs).

### Python · Mirror or turn?

In the [sprite exercise](python/tasks/34_sprite_flip.py) each `#` is a filled square and each dot is an empty square. Start with the same letter both times. Where will the tall left stroke land after a reflection? Where will it land after a clockwise quarter-turn?

<details>
<summary>Compare the three pictures</summary>

```text
START   MIRROR   TURN
####.   .####    #####
#...#   #...#    ..#.#
####.   .####    ..#.#
#..#.   .#..#    .##.#
#...#   #...#    #..#.
```

The mirror puts the stroke on the right. The turn puts it along the top. Trace the diagonal leg to check which way the letter turned. [Read the program](python/answers/34_sprite_flip.py).

</details>

For another pattern, try [the knitted diamond](python/tasks/21_knitting_chart.py), [the star diamond](rust/tasks/22_diamond.rs) or [a path through a maze](python/tasks/45_maze_runner.py).


## Run on your computer

Ask an adult before installing new tools. Use the green **Code** menu to download a ZIP, or clone the repository. Run these commands from its root.

```sh
git clone https://github.com/crowfoundry/basic86-book-samples.git
cd basic86-book-samples
python3 python/tasks/01_edgars_alien.py
cargo run --manifest-path rust/Cargo.toml --example ch02_ex1
```

Windows users can substitute `py` for `python3`. For Python graphics, run `python3 -m examples.ch18_ex1` from the `python` directory so the bundled `zm801.py` is on the module path. For ESP32, use the [virtual workbench](https://basic86.crowfoundry.com/course/microcontrollers/en/). The teaching runtime provides specific virtual devices and helper functions. Check the [hardware notes](esp32/) before transferring any idea to a physical board.

## Find your edition

The English folders above use metric measurements. The US English Python and Rust editions adapt measurements in selected programs. Every edition below has its own index, local identifiers, starters and answers.

| Edition | Python | Rust | ESP32 |
| --- | --- | --- | --- |
| English | [Python](python/INDEX.md) | [Rust](rust/INDEX.md) | [ESP32](esp32/INDEX.md) |
| English (US) | [Python](editions/en-US/python/INDEX.md) | [Rust](editions/en-US/rust/INDEX.md) | — |
| Latviešu | [Python](editions/lv/python/INDEX.md) | [Rust](editions/lv/rust/INDEX.md) | [ESP32](editions/lv/esp32/INDEX.md) |
| Deutsch | [Python](editions/de/python/INDEX.md) | [Rust](editions/de/rust/INDEX.md) | [ESP32](editions/de/esp32/INDEX.md) |
| Français | [Python](editions/fr/python/INDEX.md) | [Rust](editions/fr/rust/INDEX.md) | [ESP32](editions/fr/esp32/INDEX.md) |
| Español | [Python](editions/es/python/INDEX.md) | [Rust](editions/es/rust/INDEX.md) | [ESP32](editions/es/esp32/INDEX.md) |
| Italiano | [Python](editions/it/python/INDEX.md) | [Rust](editions/it/rust/INDEX.md) | [ESP32](editions/it/esp32/INDEX.md) |
| Svenska | [Python](editions/sv/python/INDEX.md) | [Rust](editions/sv/rust/INDEX.md) | [ESP32](editions/sv/esp32/INDEX.md) |

## How to read the folders

| Folder | When to use it |
| --- | --- |
| `examples/` | Find a complete book example. `ch02_ex1` is chapter 2, example 1. Unnumbered appendices use their own numbers. |
| `tasks/` | Start here for a challenge. Keep a copy of the original so you can begin again. |
| `answers/` | Read after an attempt. Different programs can produce the same result. |
| `mistakes/` | Programs designed to expose a mistake. Consult the comments before running. Some examples elsewhere deliberately raise an exception or stop with a panic. |
| `fragments/` | Short extracts that illustrate one idea and need surrounding code. |
| `inputs/` | Reproduce an example’s keyboard input. Some programs need no input file. |

Teachers can pair learners. One predicts the output, the other changes one value. Swap roles and explain the first line that changed. The [classroom guide](https://crowfoundry.com/basic86/schools/) explains how to continue with the interactive books.

## Checking the collection

Run `python3 check.py` to check every edition and all local documentation links. The [Rust](rust/) and [Python](python/) guides include additional checks against the reference output. The browser versions use documented teaching subsets. A desktop compiler can give different diagnostic text.

## Permission to use the samples

© 2026 SIA CrowFoundry. Personal study and classroom use are permitted under the [sample code license](LICENSE). The books, illustrations and app remain separate. [CrowFoundry](https://crowfoundry.com/)

"""zm801: the ZM-801's own library, for real computers.

The BASIC_86 Coding Academy's ZM-801 runs Python programs in its sandbox
with this library built in. This file is the same library in plain Python,
so the book's programs run unchanged on any computer with Python 3.12 or
newer: put zm801.py next to your program and ``import zm801``.

Everything is deterministic and pixel-exact with the ZM-801: the same
program draws the same picture, frame for frame.

    import zm801
    zm801.screen(160, 100)
    zm801.circle(80, 50, 30, 6, fill=True)
    zm801.text(52, 46, "HELLO", 15)
    zm801.show()

On a real computer the picture is kept in a list (``zm801.as_text()``
gives it as rows of hex digits, ``zm801.save_png(path)`` saves it). When
the program ends in a terminal and tkinter is available, a window plays
the frames (set ZM801_NO_WINDOW=1 to turn that off).
"""

import atexit
import os
import sys

__all__ = [
    "PALETTE", "screen", "cls", "plot", "pixel", "line", "rect", "circle", "text", "show",
    "image", "load", "random", "keys", "key",
]

MAX_W, MAX_H = 320, 200
MAX_FRAMES = 200

# The ZM-801's 16 colours (0 black ... 15 white; 2 green, 6 orange).
PALETTE = [
    "#000000", "#1d2b8f", "#2fb344", "#2aa8a8", "#b8322f", "#8e3fa8", "#e8862a", "#b0b0b0",
    "#5a5a5a", "#4f7fff", "#7ee07e", "#7ff0f0", "#ff7a6e", "#ff8ff0", "#f2e350", "#ffffff",
]

# 8x8 font, ASCII 32..126 then letters with diacritics (sorted): each glyph is 8 rows of 5 pixels, drawn in
# columns 1..5 of its 8x8 cell. The first character of a line is the glyph.
_FONT_DATA = r"""
  ..... ..... ..... ..... ..... ..... ..... .....
! ..#.. ..#.. ..#.. ..#.. ..#.. ..... ..#.. .....
" .#.#. .#.#. .#.#. ..... ..... ..... ..... .....
# .#.#. .#.#. ##### .#.#. ##### .#.#. .#.#. .....
$ ..#.. .#### #.#.. .###. ..#.# ####. ..#.. .....
% ##... ##..# ...#. ..#.. .#... #..## ...## .....
& .##.. #..#. #.#.. .#... #.#.# #..#. .##.# .....
' ..#.. ..#.. .#... ..... ..... ..... ..... .....
( ...#. ..#.. .#... .#... .#... ..#.. ...#. .....
) .#... ..#.. ...#. ...#. ...#. ..#.. .#... .....
* ..... ..#.. #.#.# .###. #.#.# ..#.. ..... .....
+ ..... ..#.. ..#.. ##### ..#.. ..#.. ..... .....
, ..... ..... ..... ..... ..... .##.. ..#.. .#...
- ..... ..... ..... ##### ..... ..... ..... .....
. ..... ..... ..... ..... ..... .##.. .##.. .....
/ ..... ....# ...#. ..#.. .#... #.... ..... .....
0 .###. #...# #..## #.#.# ##..# #...# .###. .....
1 ..#.. .##.. ..#.. ..#.. ..#.. ..#.. .###. .....
2 .###. #...# ....# ...#. ..#.. .#... ##### .....
3 ##### ...#. ..#.. ...#. ....# #...# .###. .....
4 ...#. ..##. .#.#. #..#. ##### ...#. ...#. .....
5 ##### #.... ####. ....# ....# #...# .###. .....
6 ..##. .#... #.... ####. #...# #...# .###. .....
7 ##### ....# ...#. ..#.. .#... .#... .#... .....
8 .###. #...# #...# .###. #...# #...# .###. .....
9 .###. #...# #...# .#### ....# ...#. .##.. .....
: ..... .##.. .##.. ..... .##.. .##.. ..... .....
; ..... .##.. .##.. ..... .##.. ..#.. .#... .....
< ...#. ..#.. .#... #.... .#... ..#.. ...#. .....
= ..... ..... ##### ..... ##### ..... ..... .....
> .#... ..#.. ...#. ....# ...#. ..#.. .#... .....
? .###. #...# ....# ...#. ..#.. ..... ..#.. .....
@ .###. #...# ....# .##.# #.#.# #.#.# .###. .....
A .###. #...# #...# ##### #...# #...# #...# .....
B ####. #...# #...# ####. #...# #...# ####. .....
C .###. #...# #.... #.... #.... #...# .###. .....
D ###.. #..#. #...# #...# #...# #..#. ###.. .....
E ##### #.... #.... ####. #.... #.... ##### .....
F ##### #.... #.... ####. #.... #.... #.... .....
G .###. #...# #.... #.### #...# #...# .#### .....
H #...# #...# #...# ##### #...# #...# #...# .....
I .###. ..#.. ..#.. ..#.. ..#.. ..#.. .###. .....
J ..### ...#. ...#. ...#. ...#. #..#. .##.. .....
K #...# #..#. #.#.. ##... #.#.. #..#. #...# .....
L #.... #.... #.... #.... #.... #.... ##### .....
M #...# ##.## #.#.# #.#.# #...# #...# #...# .....
N #...# #...# ##..# #.#.# #..## #...# #...# .....
O .###. #...# #...# #...# #...# #...# .###. .....
P ####. #...# #...# ####. #.... #.... #.... .....
Q .###. #...# #...# #...# #.#.# #..#. .##.# .....
R ####. #...# #...# ####. #.#.. #..#. #...# .....
S .#### #.... #.... .###. ....# ....# ####. .....
T ##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#.. .....
U #...# #...# #...# #...# #...# #...# .###. .....
V #...# #...# #...# #...# #...# .#.#. ..#.. .....
W #...# #...# #...# #.#.# #.#.# #.#.# .#.#. .....
X #...# #...# .#.#. ..#.. .#.#. #...# #...# .....
Y #...# #...# .#.#. ..#.. ..#.. ..#.. ..#.. .....
Z ##### ....# ...#. ..#.. .#... #.... ##### .....
[ .###. .#... .#... .#... .#... .#... .###. .....
\ ..... #.... .#... ..#.. ...#. ....# ..... .....
] .###. ...#. ...#. ...#. ...#. ...#. .###. .....
^ ..#.. .#.#. #...# ..... ..... ..... ..... .....
_ ..... ..... ..... ..... ..... ..... ##### .....
` .#... ..#.. ...#. ..... ..... ..... ..... .....
a ..... ..... .###. ....# .#### #...# .#### .....
b #.... #.... #.##. ##..# #...# #...# ####. .....
c ..... ..... .###. #.... #.... #...# .###. .....
d ....# ....# .##.# #..## #...# #...# .#### .....
e ..... ..... .###. #...# ##### #.... .###. .....
f ..##. .#..# .#... ###.. .#... .#... .#... .....
g ..... ..... .#### #...# #...# .#### ....# .###.
h #.... #.... #.##. ##..# #...# #...# #...# .....
i ..#.. ..... .##.. ..#.. ..#.. ..#.. .###. .....
j ...#. ..... ..##. ...#. ...#. ...#. #..#. .##..
k #.... #.... #..#. #.#.. ##... #.#.. #..#. .....
l .##.. ..#.. ..#.. ..#.. ..#.. ..#.. .###. .....
m ..... ..... ##.#. #.#.# #.#.# #...# #...# .....
n ..... ..... #.##. ##..# #...# #...# #...# .....
o ..... ..... .###. #...# #...# #...# .###. .....
p ..... ..... ####. #...# #...# ####. #.... #....
q ..... ..... .##.# #..## #...# .#### ....# ....#
r ..... ..... #.##. ##..# #.... #.... #.... .....
s ..... ..... .###. #.... .###. ....# ####. .....
t .#... .#... ###.. .#... .#... .#..# ..##. .....
u ..... ..... #...# #...# #...# #..## .##.# .....
v ..... ..... #...# #...# #...# .#.#. ..#.. .....
w ..... ..... #...# #...# #.#.# #.#.# .#.#. .....
x ..... ..... #...# .#.#. ..#.. .#.#. #...# .....
y ..... ..... #...# #...# #...# .#### ....# .###.
z ..... ..... ##### ...#. ..#.. .#... ##### .....
{ ...#. ..#.. ..#.. .#... ..#.. ..#.. ...#. .....
| ..#.. ..#.. ..#.. ..#.. ..#.. ..#.. ..#.. .....
} .#... ..#.. ..#.. ...#. ..#.. ..#.. .#... .....
~ ..... ..... .#... #.#.# ...#. ..... ..... .....
¡ ..... ..#.. ..... ..#.. ..#.. ..#.. ..#.. .....
¿ ..#.. ..... ..#.. .#... #.... #...# .###. .....
À .#... ..#.. .###. #...# ##### #...# #...# .....
Á ....# ...#. .###. #...# ##### #...# #...# .....
Â ..#.. .#.#. .###. #...# ##### #...# #...# .....
Ä .#.#. ..... .###. #...# ##### #...# #...# .....
Å .###. .#.#. .###. #...# ##### #...# #...# .....
Ç .###. #...# #.... #.... #.... #...# .###. ..#..
È .#... ..#.. ##### #.... ####. #.... ##### .....
É ....# ...#. ##### #.... ####. #.... ##### .....
Ê ..#.. .#.#. ##### #.... ####. #.... ##### .....
Ë .#.#. ..... ##### #.... ####. #.... ##### .....
Ì .#... ..#.. .###. ..#.. ..#.. ..#.. .###. .....
Í ....# ...#. .###. ..#.. ..#.. ..#.. .###. .....
Î ..#.. .#.#. .###. ..#.. ..#.. ..#.. .###. .....
Ï .#.#. ..... .###. ..#.. ..#.. ..#.. .###. .....
Ñ .#.#. #.#.. #...# ##..# #.#.# #..## #...# .....
Ò .#... ..#.. .###. #...# #...# #...# .###. .....
Ó ....# ...#. .###. #...# #...# #...# .###. .....
Ô ..#.. .#.#. .###. #...# #...# #...# .###. .....
Ö .#.#. ..... .###. #...# #...# #...# .###. .....
Ù .#... ..#.. #...# #...# #...# #...# .###. .....
Ú ....# ...#. #...# #...# #...# #...# .###. .....
Û ..#.. .#.#. #...# #...# #...# #...# .###. .....
Ü .#.#. ..... #...# #...# #...# #...# .###. .....
ß .###. #...# #..#. #.#.. #..#. #...# #.##. .....
à .#... ..#.. .###. ....# .#### #...# .#### .....
á ....# ...#. .###. ....# .#### #...# .#### .....
â ..#.. .#.#. .###. ....# .#### #...# .#### .....
ä .#.#. ..... .###. ....# .#### #...# .#### .....
å .###. .#.#. .###. ....# .#### #...# .#### .....
ç ..... ..... .###. #.... #.... #...# .###. ..#..
è .#... ..#.. .###. #...# ##### #.... .###. .....
é ....# ...#. .###. #...# ##### #.... .###. .....
ê ..#.. .#.#. .###. #...# ##### #.... .###. .....
ë .#.#. ..... .###. #...# ##### #.... .###. .....
ì .#... ..#.. .##.. ..#.. ..#.. ..#.. .###. .....
í ....# ...#. .##.. ..#.. ..#.. ..#.. .###. .....
î ..#.. .#.#. .##.. ..#.. ..#.. ..#.. .###. .....
ï .#.#. ..... .##.. ..#.. ..#.. ..#.. .###. .....
ñ .#.#. #.#.. #.##. ##..# #...# #...# #...# .....
ò .#... ..#.. .###. #...# #...# #...# .###. .....
ó ....# ...#. .###. #...# #...# #...# .###. .....
ô ..#.. .#.#. .###. #...# #...# #...# .###. .....
ö .#.#. ..... .###. #...# #...# #...# .###. .....
ù .#... ..#.. #...# #...# #...# #..## .##.# .....
ú ....# ...#. #...# #...# #...# #..## .##.# .....
û ..#.. .#.#. #...# #...# #...# #..## .##.# .....
ü .#.#. ..... #...# #...# #...# #..## .##.# .....
Ā .###. ..... .###. #...# ##### #...# #...# .....
ā .###. ..... .###. ....# .#### #...# .#### .....
Č .#.#. ..#.. .###. #.... #.... #.... .###. .....
č .#.#. ..#.. .###. #.... #.... #...# .###. .....
Ē .###. ..... ##### #.... ####. #.... ##### .....
ē .###. ..... .###. #...# ##### #.... .###. .....
Ģ .###. #...# #.... #.### #...# #...# .#### ..#..
ģ ...#. ..#.. .#### #...# #...# .#### ....# .###.
Ī .###. ..... .###. ..#.. ..#.. ..#.. .###. .....
ī .###. ..... .##.. ..#.. ..#.. ..#.. .###. .....
Ķ #...# #..#. #.#.. ##... #.#.. #..#. #...# ..#..
ķ #.... #.... #..#. #.#.. ##... #.#.. #..#. ..#..
Ļ #.... #.... #.... #.... #.... #.... ##### ..#..
ļ .##.. ..#.. ..#.. ..#.. ..#.. ..#.. .###. ..#..
Ņ #...# #...# ##..# #.#.# #..## #...# #...# ..#..
ņ ..... ..... #.##. ##..# #...# #...# #...# ..#..
œ ..... ..... .#.#. #.#.# #.##. #.#.. .#.## .....
Š .#.#. ..#.. .#### #.... .###. ....# ####. .....
š .#.#. ..#.. .###. #.... .###. ....# ####. .....
Ū .###. ..... #...# #...# #...# #...# .###. .....
ū .###. ..... #...# #...# #...# #..## .##.# .....
Ž .#.#. ..#.. ##### ...#. ..#.. .#... ##### .....
ž .#.#. ..#.. ##### ...#. ..#.. .#... ##### .....
"""

# Built-in pictures: digit0 ... digit9 and shapes in 8x8, the cast's faces in 16x16.
# '#' is a lit pixel, '.' an empty one.
_IMAGE_DATA = """
digit0 ..####.. .##..##. .##.###. .###.##. .##..##. .##..##. ..####.. ........
digit1 ...##... ..###... ...##... ...##... ...##... ...##... .######. ........
digit2 ..####.. .##..##. .....##. ....##.. ...##... ..##.... .######. ........
digit3 ..####.. .##..##. .....##. ...###.. .....##. .##..##. ..####.. ........
digit4 ....##.. ...###.. ..####.. .##.##.. .######. ....##.. ....##.. ........
digit5 .######. .##..... .#####.. .....##. .....##. .##..##. ..####.. ........
digit6 ..####.. .##..... .##..... .#####.. .##..##. .##..##. ..####.. ........
digit7 .######. .....##. ....##.. ...##... ..##.... ..##.... ..##.... ........
digit8 ..####.. .##..##. .##..##. ..####.. .##..##. .##..##. ..####.. ........
digit9 ..####.. .##..##. .##..##. ..#####. .....##. ....##.. ..###... ........
heart .##..##. ######## ######## ######## .######. ..####.. ...##... ........
star ...##... ...##... ######## .######. ..####.. .##..##. .#....#. ........
smiley ..####.. .#....#. #.#..#.# #......# #.#..#.# #..##..# .#....#. ..####..
arrow ....#... ....##.. #######. ######## #######. ....##.. ....#... ........
house ...##... ..####.. .######. ######## .##..##. .##..##. .##..##. ........
tree ...##... ..####.. .######. ..####.. .######. ######## ...##... ...##...
oskar ....#..#..#..... ...##########... ..############.. ..##........##.. .##..........##. .#..##....##..#. .#..##....##..#. .#............#. .#.....##.....#. .#............#. .#..#......#..#. .#...######...#. ..#..........#.. ...##......##... .....######..... ................
laura .....######..... ...##########... ..############.. .###........###. .##..........##. .#.####..####.#. .#.#..#..#..#.#. .#.####..####.#. .#......#.....#. .#.....##.....#. .#............#. .#....####....#. .##..........##. .###.##..##.###. .##...####...##. ................
strictland ................ .....######..... ...##......##... ..#..........#.. .#............#. .#.###....###.#. .#..#......#..#. .#............#. ##.....##.....## .#............#. .#..########..#. .#.##########.#. .#............#. ..#...####...#.. ...##......##... .....######.....
zm801 ................ .##############. .#............#. .#.##########.#. .#.#........#.#. .#.#.##.....#.#. .#.#........#.#. .#.#.####...#.#. .#.##########.#. .#............#. .##############. ......####...... ...##########... ..#.#.#.#.#.#.#. .##############. ................
"""


def _parse_font():
    font = {}
    for ln in _FONT_DATA.split("\n"):
        if len(ln) < 3:
            continue
        rows = ln[2:].split()
        font[ln[0]] = [sum(1 << (k + 1) for k, ch in enumerate(r) if ch == "#") for r in rows]
    return font


def _parse_images():
    images = {}
    for ln in _IMAGE_DATA.strip().split("\n"):
        name, *rows = ln.split()
        images[name] = rows
    return images


_FONT = _parse_font()
_IMAGES = _parse_images()


class _State:
    def __init__(self):
        self.w = 0
        self.h = 0
        self.fb = None
        self.frames = []
        self.keys = None


_s = _State()


def _num(v):
    # pixels are whole numbers: 2.5 is not a place on the screen
    if not isinstance(v, int):
        raise TypeError(f"zm801: pixel positions and sizes must be whole numbers (int), not {type(v).__name__}")
    return int(v)


def _colour(c):
    if not isinstance(c, int):
        raise TypeError(f"zm801: a colour must be a whole number (int), not {type(c).__name__}")
    if not 0 <= c <= 15:
        raise ValueError("zm801: colours go from 0 to 15")
    return int(c)


def _ensure():
    if _s.fb is None:
        screen()


def screen(w=160, h=100):
    """Graphics mode: a w x h canvas (at most 320 x 200), cleared to colour 0."""
    w, h = _num(w), _num(h)
    if not (1 <= w <= MAX_W and 1 <= h <= MAX_H):
        raise ValueError("zm801: the screen is at most 320 x 200 pixels")
    first = _s.fb is None
    _s.w, _s.h = w, h
    _s.fb = [0] * (w * h)
    _s.frames = []
    if first:
        atexit.register(_at_exit)


def cls(c=0):
    """Clears the screen to colour c."""
    _ensure()
    c = _colour(c)
    _s.fb = [c] * (_s.w * _s.h)


def _plot(x, y, c):
    if 0 <= x < _s.w and 0 <= y < _s.h:
        _s.fb[y * _s.w + x] = c


def _hline(x1, x2, y, c):
    if 0 <= y < _s.h:
        for x in range(max(x1, 0), min(x2, _s.w - 1) + 1):
            _s.fb[y * _s.w + x] = c


def plot(x, y, c):
    """Sets one pixel (points off the screen are ignored)."""
    _ensure()
    _plot(_num(x), _num(y), _colour(c))


def pixel(x, y):
    """The colour of a pixel, or None off the screen."""
    _ensure()
    x, y = _num(x), _num(y)
    if 0 <= x < _s.w and 0 <= y < _s.h:
        return _s.fb[y * _s.w + x]
    return None


def line(x1, y1, x2, y2, c):
    """A straight line (Bresenham's algorithm)."""
    _ensure()
    x1, y1, x2, y2, c = _num(x1), _num(y1), _num(x2), _num(y2), _colour(c)
    dx, dy = abs(x2 - x1), -abs(y2 - y1)
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    err = dx + dy
    while True:
        _plot(x1, y1, c)
        if x1 == x2 and y1 == y2:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x1 += sx
        if e2 <= dx:
            err += dx
            y1 += sy


def rect(x, y, w, h, c, fill=False):
    """A rectangle w x h with its top-left corner at (x, y)."""
    _ensure()
    x, y, w, h, c = _num(x), _num(y), _num(w), _num(h), _colour(c)
    if w <= 0 or h <= 0:
        return
    if fill:
        for yy in range(max(y, 0), min(y + h, _s.h)):
            _hline(x, x + w - 1, yy, c)
        return
    _hline(x, x + w - 1, y, c)
    _hline(x, x + w - 1, y + h - 1, c)
    for yy in range(max(y, 0), min(y + h, _s.h)):
        _plot(x, yy, c)
        _plot(x + w - 1, yy, c)


def circle(x, y, r, c, fill=False):
    """A circle of radius r around (x, y) (the midpoint algorithm)."""
    _ensure()
    cx, cy, r, c = _num(x), _num(y), _num(r), _colour(c)
    if r < 0:
        return
    px, py, err = r, 0, 1 - r
    while px >= py:
        if fill:
            _hline(cx - px, cx + px, cy + py, c)
            _hline(cx - px, cx + px, cy - py, c)
            _hline(cx - py, cx + py, cy + px, c)
            _hline(cx - py, cx + py, cy - px, c)
        else:
            for ax, ay in ((px, py), (py, px), (-py, px), (-px, py), (-px, -py), (-py, -px), (py, -px), (px, -py)):
                _plot(cx + ax, cy + ay, c)
        py += 1
        if err < 0:
            err += 2 * py + 1
        else:
            px -= 1
            err += 2 * (py - px) + 1


def text(x, y, s, c):
    """Writes text with the built-in 8x8 font (ASCII plus the letters of the book languages; others show as "?")."""
    _ensure()
    x0, y, c = _num(x), _num(y), _colour(c)
    x = x0
    for ch in str(s):
        if ch == "\n":
            x, y = x0, y + 8
            continue
        rows = _FONT.get(ch, _FONT["?"])
        for ry, bits in enumerate(rows):
            for rx in range(8):
                if bits >> rx & 1:
                    _plot(x + rx, y + ry, c)
        x += 8


def show():
    """Records a frame (the console plays the frames like a flip-book)."""
    _ensure()
    if len(_s.frames) < MAX_FRAMES:
        _s.frames.append(list(_s.fb))
    else:
        _s.frames[-1] = list(_s.fb)


def image(name):
    """A built-in picture as a list of strings ('#' lit, '.' empty)."""
    if name not in _IMAGES:
        raise ValueError(f"zm801: there is no image called {name!r}")
    return list(_IMAGES[name])


def load(rows, x=0, y=0, c=15):
    """Draws a picture given as strings: '#' in colour c, a hex digit 0-f in
    that colour; anything else is see-through."""
    _ensure()
    x, y, c = _num(x), _num(y), _colour(c)
    for ry, row in enumerate(rows):
        for rx, ch in enumerate(str(row)):
            if ch == "#":
                _plot(x + rx, y + ry, c)
            elif ch in "0123456789abcdefABCDEF":
                _plot(x + rx, y + ry, int(ch, 16))


class _Random:
    """A small, documented generator (xorshift32): the same seed gives the
    same numbers on the ZM-801 and on every computer."""

    def __init__(self, seed):
        if isinstance(seed, bool) or not isinstance(seed, int):
            raise TypeError("zm801: the seed is a whole number")
        self._x = seed & 0xFFFFFFFF or 2463534242

    def _next(self):
        x = self._x
        x ^= (x << 13) & 0xFFFFFFFF
        x ^= x >> 17
        x ^= (x << 5) & 0xFFFFFFFF
        self._x = x
        return x

    def randint(self, a, b):
        """A whole number from a to b (both included)."""
        if isinstance(a, bool) or isinstance(b, bool) or not isinstance(a, int) or not isinstance(b, int):
            raise TypeError("zm801: randint needs whole numbers")
        if a > b:
            raise ValueError("zm801: randint(a, b) needs a <= b")
        n = b - a + 1
        if n > 0x100000000:
            raise ValueError("zm801: the range of randint is too big")
        return a + self._next() % n

    def choice(self, xs):
        """One element of a list, tuple or string."""
        if len(xs) == 0:
            raise IndexError("Cannot choose from an empty sequence")
        return xs[self._next() % len(xs)]

    def shuffle(self, xs):
        """Shuffles a list in place."""
        for i in range(len(xs) - 1, 0, -1):
            j = self._next() % (i + 1)
            xs[i], xs[j] = xs[j], xs[i]


def random(seed):
    """A random number generator starting from seed."""
    return _Random(seed)


def keys(text):
    """Scripts the keys key() returns (for interactive tasks)."""
    _s.keys = list(str(text))


def key():
    """The next key: from keys(...) when scripted, else the next character
    of the program's input. '' when there are none left."""
    if _s.keys is not None:
        return _s.keys.pop(0) if _s.keys else ""
    return sys.stdin.read(1)


def as_text():
    """The current picture as rows of hex digits (one per pixel)."""
    _ensure()
    return "\n".join("".join("%x" % v for v in _s.fb[y * _s.w:(y + 1) * _s.w]) for y in range(_s.h))


def save_png(path, scale=4):
    """Saves the current picture as a PNG file (each pixel scale x scale)."""
    import struct
    import zlib

    _ensure()
    rgb = [bytes.fromhex(p[1:]) for p in PALETTE]
    raw = bytearray()
    for y in range(_s.h * scale):
        raw.append(0)
        row = _s.fb[(y // scale) * _s.w:(y // scale + 1) * _s.w]
        for v in row:
            raw += rgb[v] * scale

    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)

    head = struct.pack(">IIBBBBB", _s.w * scale, _s.h * scale, 8, 2, 0, 0, 0)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", head) + chunk(b"IDAT", zlib.compress(bytes(raw))) + chunk(b"IEND", b""))


def _final_frames():
    # the last frame is always the final picture
    frames = list(_s.frames)
    if not frames or frames[-1] != _s.fb:
        if len(frames) < MAX_FRAMES:
            frames.append(list(_s.fb))
        else:
            frames[-1] = list(_s.fb)
    return frames


def _at_exit():
    frames = _final_frames()
    out = os.environ.get("ZM801_SCREEN_OUT")
    if out:
        # for BASIC_86's difftest: size, frame count and the final picture
        with open(out, "w") as f:
            f.write(f"{_s.w} {_s.h} {len(frames)}\n")
            for y in range(_s.h):
                f.write("".join("%x" % v for v in frames[-1][y * _s.w:(y + 1) * _s.w]) + "\n")
        return
    if os.environ.get("ZM801_NO_WINDOW") or not sys.stdout.isatty():
        return
    try:
        import tkinter
    except ImportError:
        return
    _window(tkinter, frames)


def _window(tkinter, frames, scale=4):
    root = tkinter.Tk()
    root.title("ZM-801")
    img = tkinter.PhotoImage(width=_s.w * scale, height=_s.h * scale)
    tkinter.Label(root, image=img, bg="black").pack()

    def paint(k):
        fb = frames[k]
        rows = []
        for y in range(_s.h):
            row = "{" + " ".join(PALETTE[fb[y * _s.w + x]] for x in range(_s.w) for _ in range(scale)) + "}"
            rows.extend([row] * scale)
        img.put(" ".join(rows))
        if k + 1 < len(frames):
            root.after(125, paint, k + 1)

    paint(0)
    root.mainloop()

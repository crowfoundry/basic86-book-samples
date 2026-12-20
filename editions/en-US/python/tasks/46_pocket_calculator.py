# TASK: Pocket calculator
# POINTS: 20
# BOOK: 38
# GOAL: Read sums until the input ends. Cut each into tokens, then work it out
# with one function per rule: expression (+ -), term (* /), factor
# (number, minus, brackets). Report mistakes with your own CalcError.
# Print whole results without .0.
# INPUT:
# 2 + 3 * 4
# (2 + 3) * 4
# -3 + 10 / 4
# 100 - 7 * (2 + 3) / 5
# 7 / (2 - 2)
# 2 * (3 + 4
# 3 $ 4
# END
# EXPECT:
# 2 + 3 * 4 = 14
# (2 + 3) * 4 = 20
# -3 + 10 / 4 = -0.5
# 100 - 7 * (2 + 3) / 5 = 93
# 7 / (2 - 2) -> Error: division by zero
# 2 * (3 + 4 -> Error: missing )
# 3 $ 4 -> Error: unexpected '$' at position 3
# END
# A pocket calculator
class CalcError(Exception):
    pass


def tokens(text):
    """Numbers and symbols, without spaces."""
    # TODO: numbers, + - * / ( ), skip spaces, and
    # raise CalcError for anything else.
    return text.split()


while True:
    try:
        line = input()
    except EOFError:
        break
    # TODO: work the sum out with expression(),
    # term() and factor(), and catch CalcError.
    print(line, "->", tokens(line))

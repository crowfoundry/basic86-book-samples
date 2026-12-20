# A pocket calculator that reads sums:
# first cut the text into tokens, then
# work them out, one function per rule.
class CalcError(Exception):
    pass


def tokens(text):
    """Numbers and symbols, without spaces."""
    found = []
    number = ""  # digits of a number so far
    for i, ch in enumerate(text):
        if "0" <= ch <= "9":
            number += ch
            continue
        if number != "":
            found.append(number)
            number = ""
        if ch in "+-*/()":
            found.append(ch)
        elif ch != " ":
            place = f"at position {i + 1}"
            raise CalcError(
                f"unexpected {ch!r} " + place)
    if number != "":
        found.append(number)
    return found


def divide(a, b):
    if b == 0:
        raise CalcError("division by zero")
    return a / b


class Parser:
    def __init__(self, text):
        self.tokens = tokens(text)
        self.pos = 0

    def peek(self):
        """The next token ("" at the end)."""
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return ""

    def take(self):
        token = self.peek()
        self.pos += 1
        return token

    def expression(self):
        """Terms joined by + or -."""
        value = self.term()
        while self.peek() in ["+", "-"]:
            if self.take() == "+":
                value += self.term()
            else:
                value -= self.term()
        return value

    def term(self):
        """Factors joined by * or /."""
        value = self.factor()
        while self.peek() in ["*", "/"]:
            sign = self.take()
            right = self.factor()
            if sign == "*":
                value *= right
            else:
                value = divide(value, right)
        return value

    def factor(self):
        """A number, a minus and a factor, or
        an expression in brackets."""
        token = self.take()
        if token == "-":
            return -self.factor()
        if token == "(":
            value = self.expression()
            if self.take() != ")":
                raise CalcError("missing )")
            return value
        if (token != ""
                and "0" <= token[0] <= "9"):
            return int(token)
        raise CalcError("a number is missing")


def calculate(text):
    parser = Parser(text)
    value = parser.expression()
    if parser.peek() != "":
        raise CalcError(
            "Unexpected text after "
            "the calculation")
    return value


while True:
    try:
        line = input()
    except EOFError:
        break  # no more sums
    try:
        value = calculate(line)
    except CalcError as e:
        print(line, "-> Error:", e)
        continue
    if value == int(value):
        value = int(value)  # 93.0 prints as 93
    print(line, "=", value)

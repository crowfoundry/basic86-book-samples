class CalcError(Exception):
    pass

def tokens(text):
    result = []
    number = ""
    for pos, ch in enumerate(text + " ", 1):
        if "0" <= ch <= "9":
            number += ch
            continue
        if number != "":
            result.append(int(number))
            number = ""
        if ch in "+-*/()":
            result.append(ch)
        elif ch != " ":
            where = f"at position {pos}"
            raise CalcError(
                f"unexpected {ch!r} {where}")
    return result

class Parser:
    def __init__(self, text):
        self.items = tokens(text) + [None]
        self.pos = 0

    def peek(self):
        return self.items[self.pos]

    def take(self):
        self.pos += 1
        return self.items[self.pos - 1]

    def expression(self):
        value = self.term()
        while self.peek() in ("+", "-"):
            if self.take() == "+":
                value += self.term()
            else:
                value -= self.term()
        return value

    def term(self):
        value = self.factor()
        while self.peek() in ("*", "/"):
            if self.take() == "*":
                value *= self.factor()
                continue
            divisor = self.factor()
            if divisor == 0:
                why = "division by zero"
                raise CalcError(why)
            value /= divisor
        return value

    def factor(self):
        item = self.take()
        if isinstance(item, int):
            return item
        if item == "-":
            return -self.factor()
        if item == "(":
            value = self.expression()
            if self.take() != ")":
                raise CalcError("missing )")
            return value
        raise CalcError("a number is missing")

def calculate(text):
    parser = Parser(text)
    value = parser.expression()
    if parser.peek() is not None:
        raise CalcError(
            "Unexpected text after "
            "the calculation")
    return value

while True:
    try:
        line = input()
    except EOFError:
        break
    try:
        print(line, "=", calculate(line))
    except CalcError as e:
        print(line, "-> Error:", e)

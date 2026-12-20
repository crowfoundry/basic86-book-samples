def shift(text, k):
    result = ""
    for ch in text:
        if "a" <= ch <= "z":
            place = ord(ch) - ord("a")
            place = (place + k) % 26
            ch = chr(place + ord("a"))
        result += ch
    return result

secret = shift("see you on thursday", 3)
print(secret)
print(shift(secret, -3))

# The secret cipher, proven with asserts.
def shift(text, k):
    """Moves every small letter k places on."""
    result = ""
    for ch in text:
        if "a" <= ch <= "z":
            place = ord(ch) - ord("a")  # 0..25
            place = (place + k) % 26
            result += chr(place + ord("a"))
        else:
            result += ch  # not a small letter
    return result


assert shift("abc", 1) == "bcd", "a known word"
assert shift("xyz", 3) == "abc", "wrapping"
assert shift("a b", 1) == "b c", "a space"
secret = shift("option", 5)
assert shift(secret, -5) == "option", "back"
print("All 4 checks passed.")

note = "wkh nhwwoh lv vwloo qrw doorzhg"
print(shift(note, -3))

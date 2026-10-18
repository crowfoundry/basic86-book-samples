# TASK: Secret cipher
# POINTS: 15
# BOOK: 36
# GOAL: Write shift(text, k) that moves every small letter k places on in the
# alphabet (wrapping from z to a) and leaves everything else. Prove it
# with four asserts (a known word, wrapping, a space, decoding gives the
# text back), then decode the Compiler's note with a shift of -3.
# EXPECT:
# All 4 checks passed.
# the kettle is still not allowed
# END
# The secret cipher
def shift(text, k):
    """Moves every small letter k places on."""
    result = ""
    for ch in text:
        # TODO: wrap from z back to a, and leave
        # anything that is not a small letter.
        result += chr(ord(ch) + k)
    return result


assert shift("abc", 1) == "bcd", "a known word"
assert shift("xyz", 3) == "abc", "wrapping"
# TODO: two more asserts, then print the message.
note = "wkh nhwwoh lv vwloo qrw doorzhg"
print(shift(note, -3))

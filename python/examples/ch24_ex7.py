text = "Room 14 opens at 4"
vowels = 0
digits = ""
for ch in text.lower():
    if ch in "aeiou":
        vowels += 1
    elif ch.isdigit():
        digits = digits + ch
print("Vowels:", vowels, "digits:", digits)
print("Room".isalpha(), "14".isdigit())

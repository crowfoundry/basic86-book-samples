# Word detective: words, the longest word,
# words that read the same both ways, vowels.
sentence = ("Pia saw a racecar at noon "
            + "and Option did a level jump")
words = sentence.split()
print("Words:", len(words))

longest = ""
for word in words:
    if len(word) > len(longest):
        longest = word
print("Longest:", longest)

same = []
for word in words:
    # [::-1] reads the word backwards
    if len(word) > 1 and word == word[::-1]:
        same.append(word)
print("Same both ways:", " ".join(same))

vowels = 0
for ch in sentence.lower():
    if ch in "aeiou":
        vowels = vowels + 1
print("Vowels:", vowels)

# TASK: Word detective
# POINTS: 10
# BOOK: 24
# GOAL: For the sentence in the starter, print the number of words, the
# longest word, the words that read the same backwards (longer than one
# letter), and the number of vowels.
# EXPECT:
# Words: 12
# Longest: racecar
# Same both ways: racecar noon did level
# Vowels: 19
# END
# Word detective
sentence = ("Pia saw a racecar at noon "
            + "and Option did a level jump")
words = sentence.split()
print("Words:", len(words))
# TODO: the longest word, the words that read
# the same both ways, and the vowels.

# A mistake on purpose, from chapter 14, "Indents are not decoration".
# The ZM-801 refused to run it, and real Python refuses too:
#     python3 mistakes/ch14_ex2.py
# Read the last line of the complaint, then fix it.

temperature = 9
if temperature < 12:
print("Take a coat.")

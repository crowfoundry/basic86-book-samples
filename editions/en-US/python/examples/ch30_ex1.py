def shout(text):
    return text.upper() + "!"

say = shout
print(say("next please"))
for job in [shout, len]:
    print(job("Room 14"))

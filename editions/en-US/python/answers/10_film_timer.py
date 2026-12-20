# The film timer: seconds into h, min and s.
film = 7385

print("One film:", film, "s")
hours, rest = divmod(film, 3600)
minutes, seconds = divmod(rest, 60)
print("That is", hours, "h", minutes, "min",
      seconds, "s")

three = film * 3
print("Three films:", three, "s")
hours, rest = divmod(three, 3600)
minutes, seconds = divmod(rest, 60)
print("That is", hours, "h", minutes, "min",
      seconds, "s")

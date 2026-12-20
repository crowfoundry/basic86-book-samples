# TASK: Film timer
# POINTS: 10
# BOOK: 10
# GOAL: The club film lasts 7385 seconds. Print it in hours, minutes and
# seconds with divmod, then the same for three films in a row.
# EXPECT:
# One film: 7385 s
# That is 2 h 3 min 5 s
# Three films: 22155 s
# That is 6 h 9 min 15 s
# END
# The film timer
film = 7385
print("One film:", film, "s")
hours, rest = divmod(film, 3600)
# TODO: split rest into minutes and seconds,
# print the line, then do it all for three films.

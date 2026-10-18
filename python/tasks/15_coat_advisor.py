# TASK: Coat advisor
# POINTS: 10
# BOOK: 14
# GOAL: Read the temperature and whether it rains (yes or no). Below 5: winter
# coat; below 13: jacket; otherwise T-shirt. If it rains, add "and an
# umbrella". Print the temperature, rain or dry, and the advice.
# INPUT:
# 12
# yes
# END
# EXPECT:
# 12 degrees, rain: jacket and an umbrella.
# END
# The coat advisor
temperature = int(input())
raining = input() == "yes"

if temperature < 5:
    advice = "winter coat"
else:
    advice = "T-shirt"
# TODO: a jacket below 13, and an umbrella
# when it rains.

weather = "rain" if raining else "dry"
print(f"{temperature} degrees, {weather}:", advice + ".")

# TASK: Coat advisor
# POINTS: 10
# BOOK: 14
# GOAL: Read the temperature in °F and whether it rains (yes or no). Below 41:
# winter coat; below 56: jacket; otherwise T-shirt. If it rains, add
# "and an umbrella". Print the temperature, rain or dry, and the advice.
# INPUT:
# 54
# yes
# END
# EXPECT:
# 54 degrees, rain: jacket and an umbrella.
# END
# The coat advisor
temperature = int(input())
raining = input() == "yes"

if temperature < 41:
    advice = "winter coat"
else:
    advice = "T-shirt"
# TODO: a jacket below 56, and an umbrella
# when it rains.

weather = "rain" if raining else "dry"
print(f"{temperature} degrees, {weather}:", advice + ".")

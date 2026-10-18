# The coat advisor: clothes first,
# then a separate question about the rain.
temperature = int(input())
raining = input() == "yes"

if temperature < 5:
    advice = "winter coat"
elif temperature < 13:
    advice = "jacket"
else:
    advice = "T-shirt"

if raining:
    advice = advice + " and an umbrella"

weather = "rain" if raining else "dry"
print(f"{temperature} degrees, {weather}:",
      advice + ".")

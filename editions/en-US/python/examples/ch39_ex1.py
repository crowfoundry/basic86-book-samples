def display(bus, minutes, now):
    if minutes < 1:
        return f"{bus:>3} now"
    if minutes > 20:
        h, m = divmod(now + minutes, 60)
        return f"{bus:>3} at {h}:{m:02d}"
    return f"{bus:>3} in {minutes} min"

now = 14 * 60 + 10
for bus, minutes in [(7, 4), (3, 0), (12, 25)]:
    print(display(bus, minutes, now))

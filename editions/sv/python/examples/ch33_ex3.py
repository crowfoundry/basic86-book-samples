def dela(kex, hundar):
    if kex < 0:
        varfor = "kex kan inte vara negativa"
        raise ValueError(varfor)
    return kex // hundar

for kex, hundar in [(12, 3), (-5, 2), (9, 0)]:
    try:
        var = dela(kex, hundar)
        print(f"{kex} till {hundar}: {var}")
    except ValueError as e:
        print("Vägrade:", e)
    except ZeroDivisionError as e:
        print("Inga hundar i dag:", e)

def kekse_teilen(kekse, hunde):
    if kekse < 0:
        warum = "Kekse gibt es nicht negativ"
        raise ValueError(warum)
    return kekse // hunde

for kekse, hunde in [(12, 3), (-5, 2),
                     (9, 0)]:
    try:
        jeder = kekse_teilen(kekse, hunde)
        print(f"{kekse} für {hunde}: {jeder}")
    except ValueError as e:
        print("Abgelehnt:", e)
    except ZeroDivisionError as e:
        print("Heute keine Hunde:", e)

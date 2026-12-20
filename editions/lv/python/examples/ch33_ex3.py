def sadalit(cepumi, suni):
    if cepumi < 0:
        kapec = "cepumu nevar būt mazāk par 0"
        raise ValueError(kapec)
    return cepumi // suni

for cepumi, suni in [(12, 3), (-5, 2),
                     (9, 0)]:
    try:
        katram = sadalit(cepumi, suni)
        print(f"{cepumi} uz {suni}: {katram}")
    except ValueError as e:
        print("Atteikts:", e)
    except ZeroDivisionError as e:
        print("Šodien suņu nav:", e)

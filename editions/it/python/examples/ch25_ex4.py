scaffali = {"Arte a pixel": 7, "Maglia": 3,
            "Il gatto del faro": 12}
scaffali["Draghi"] = 9
scaffali["Arte a pixel"] = 2
del scaffali["Il gatto del faro"]
for titolo, scaffale in scaffali.items():
    print(f"{titolo:<14}scaffale {scaffale}")

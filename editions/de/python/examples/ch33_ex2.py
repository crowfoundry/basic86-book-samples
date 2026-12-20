def hundejahre(text):
    try:
        alter = int(text)
    except ValueError as e:
        print("Keine Zahl:", e)
    else:
        print(alter, "sind", alter * 7,
              "Hundejahre")
    finally:
        print("(gefragt nach",
              repr(text) + ")")

hundejahre("4")
hundejahre("vier")

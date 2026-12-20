# Options Kekse: Ein ganzer Tag braucht 3.
kekse = 20
pro_tag = 3
tag = 0

while kekse >= pro_tag:
    kekse = kekse - pro_tag
    tag = tag + 1
    print(f"Tag {tag}: noch {kekse}")

print(kekse, "bleiben fürs Wochenende")

assert desplazar("abc", 3) == "def"
assert desplazar("xyz", 3) == "abc"
assert desplazar("a b", 1) == "b c"
for palabra in ["option", "zm801", ""]:
    for k in range(-30, 30):
        vuelta = desplazar(desplazar(palabra, k),
                           -k)
        assert vuelta == palabra, palabra

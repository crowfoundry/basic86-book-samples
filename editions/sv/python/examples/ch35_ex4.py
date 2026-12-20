def gissa(lag, hog, hemligt, nr=1):
    mitten = (lag + hog) // 2
    print(f"Försök {nr}: {mitten}?", end=" ")
    if mitten == hemligt:
        print("Ja!")
        return nr
    if mitten < hemligt:
        print("Högre.")
        return gissa(mitten + 1, hog,
                     hemligt, nr + 1)
    print("Lägre.")
    return gissa(lag, mitten - 1,
                 hemligt, nr + 1)

print("Hittat på", gissa(1, 100, 37), "försök")

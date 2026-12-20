class ZuHeiss(Exception):
    pass

def heizen(grad):
    if grad > 100:
        warum = f"{grad} Grad in Raum 14"
        raise ZuHeiss(warum)
    print("Wasserkocher bei", grad, "Grad")

for grad in [80, 120]:
    try:
        heizen(grad)
    except ZuHeiss:
        print("Kocher aus! Ab zum Compiler.")
        raise

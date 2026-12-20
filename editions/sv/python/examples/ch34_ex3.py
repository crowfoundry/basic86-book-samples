def rand(farg, varv):
    for v in range(varv):
        yield farg

def halsduk():
    while True:
        yield from rand("grön", 2)
        yield from rand("vit", 2)

stickning = halsduk()
for dag in range(1, 6):
    print("Torsdag", dag, next(stickning))

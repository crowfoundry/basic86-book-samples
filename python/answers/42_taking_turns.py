# Three jobs share one ZM-801, taking turns.
def knit(rows):
    for row in range(1, rows + 1):
        yield f"Pia knits row {row}"


def draw(pixels):
    for pixel in range(1, pixels + 1):
        yield f"Edgar draws pixel {pixel}"


def again(times):
    for n in range(1, times + 1):
        yield f"Lina says again {n}"


queue = [knit(3), draw(2), again(4)]
turns = 0
while len(queue) > 0:
    job = queue.pop(0)  # whose turn is it?
    try:
        print(next(job))
        turns += 1
    except StopIteration:
        continue  # finished: it leaves
    queue.append(job)  # back of the queue
print(f"All done after {turns} turns")

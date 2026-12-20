def job(name, work):
    count = 0
    while True:
        count += 1
        yield f"{name} {work} {count}"

jobs = [job("Pia", "knits row"),
        job("Edgar", "draws pixel"),
        job("Lina", "says again")]
for round_number in range(1, 3):
    print("Round", round_number)
    for job in jobs:
        print("  " + next(job))

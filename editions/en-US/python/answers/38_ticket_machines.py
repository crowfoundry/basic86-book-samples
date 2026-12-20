# Ticket machines that remember their count.
def make_machine(letter):
    count = 0

    def next_ticket():
        nonlocal count  # the machine's own
        count += 1
        return letter + str(count)

    return next_ticket


machine_a = make_machine("A")
machine_b = make_machine("B")
tickets = [machine_a(), machine_b(),
           machine_a(), machine_a(),
           machine_b()]
print(" ".join(tickets))

times = [("Pia", 47), ("Edgar", 44),
         ("Benny", 52), ("Lina", 41)]
# sort by the second part of each pair
order = sorted(times, key=lambda pair: pair[1])
name, seconds = order[0]
print(f"Fastest: {name} {seconds} s")
print("Order:", ", ".join(p[0] for p in order))

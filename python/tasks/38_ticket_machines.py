# TASK: Ticket machines
# POINTS: 15
# BOOK: 30
# GOAL: Write make_machine(letter) that returns a function giving the next
# ticket (A1, A2, ...) and remembers its own count. Serve two queues in
# turns, then sort the sack-race times by time with key=.
# EXPECT:
# A1 B1 A2 A3 B2
# Fastest: Lina 41 s
# Order: Lina, Edgar, Pia, Benny
# END
# Ticket machines
def make_machine(letter):
    count = 0

    def next_ticket():
        # TODO: tell Python that count is the
        # machine's own count, not a new name.
        count += 1
        return letter + str(count)

    return next_ticket


machine_a = make_machine("A")
# TODO: a machine for B, and the tickets
# A1 B1 A2 A3 B2 on one line.
print(machine_a())

times = [("Pia", 47), ("Edgar", 44),
         ("Benny", 52), ("Lina", 41)]
# TODO: sort by time, print the fastest and the order.

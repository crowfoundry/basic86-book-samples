# Orddetektiven: ord, det längsta ordet, ord
# som läses likadant åt båda hållen, vokaler.
mening = ("Pia såg en kajak i viken "
          + "och Option tittade på en radar")
orden = mening.split()
print("Ord:", len(orden))

langsta = ""
for o in orden:
    if len(o) > len(langsta):
        langsta = o
print("Längst:", langsta)

samma = []
for o in orden:
    # [::-1] läser ordet baklänges
    if len(o) > 1 and o == o[::-1]:
        samma.append(o)
print("Samma baklänges:", " ".join(samma))

vokaler = 0
for tecken in mening.lower():
    if tecken in "aeiouyåäö":
        vokaler = vokaler + 1
print("Vokaler:", vokaler)

# Ett hus med tak, en sol och en skylt.
import zm801

zm801.screen()  # 160 x 100, helt svart
# y växer nedåt: marken ligger längst ner,
# så den har ett stort y
zm801.rect(0, 80, 160, 20, 2, fill=True)
zm801.rect(55, 50, 40, 30, 15, fill=True)
# taket: två linjer som möts vid (75, 30)
zm801.line(55, 50, 75, 30, 6)
zm801.line(75, 30, 95, 50, 6)
zm801.circle(130, 20, 10, 6, fill=True)
zm801.text(63, 62, "HEM", 0)
print("Bilden är klar.")

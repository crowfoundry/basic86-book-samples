# Eine Kurve und eine Gerade, und wo sie
# sich treffen. Pixel sind ganze Zahlen,
# also rechnen wir mit //.
import zm801

zm801.screen()
zm801.line(0, 90, 159, 90, 15)  # x-Achse
zm801.line(80, 0, 80, 99, 15)   # y-Achse

treffen_x = 0
treffen_y = 0
for x in range(160):
    kurve = 90 - (x - 80) ** 2 // 80
    gerade = 90 - x // 2
    zm801.plot(x, kurve, 2)
    zm801.plot(x, gerade, 6)
    if kurve == gerade:
        treffen_x = x
        treffen_y = kurve
print(f"Sie treffen sich bei ({treffen_x}, "
      f"{treffen_y})")

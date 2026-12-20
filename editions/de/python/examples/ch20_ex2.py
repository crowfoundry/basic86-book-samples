import zm801

def kiefer_zeichnen(x, hoehe):
    oben = 85 - hoehe
    haelfte = hoehe // 3
    zm801.line(x, oben, x - haelfte, 85, 2)
    zm801.line(x, oben, x + haelfte, 85, 2)
    zm801.line(x - haelfte, 85,
               x + haelfte, 85, 2)
    zm801.rect(x - 1, 85, 3, 5, 6, fill=True)

zm801.screen()
zm801.line(0, 90, 159, 90, 2)
for i in range(5):
    kiefer_zeichnen(16 + i * 32,
                    25 + i % 2 * 15)

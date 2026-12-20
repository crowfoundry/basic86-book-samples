# Edgara mežs: viena funkcija, pieci koki.
import zm801


def zimet_koku(x, augstums):
    """Oranžs stumbrs ar zaļu vainagu."""
    virsotne = 90 - augstums  # y aug uz leju
    zm801.rect(x - 2, virsotne, 4, augstums, 6,
               fill=True)
    zm801.circle(x, virsotne, 8, 2, fill=True)


zm801.screen()
zimet_koku(20, 20)
zimet_koku(50, 30)
zimet_koku(80, 25)
zimet_koku(110, 35)
zimet_koku(140, 15)
print("Iestādīti 5 koki")

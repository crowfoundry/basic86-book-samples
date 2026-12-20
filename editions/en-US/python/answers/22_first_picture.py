# A house with a roof, a sun and a sign.
import zm801

zm801.screen()  # 160 x 100, all black
# y grows downwards: the ground is at the
# bottom, so it has a big y
zm801.rect(0, 80, 160, 20, 2, fill=True)
zm801.rect(55, 50, 40, 30, 15, fill=True)
# the roof: two lines that meet at (75, 30)
zm801.line(55, 50, 75, 30, 6)
zm801.line(75, 30, 95, 50, 6)
zm801.circle(130, 20, 10, 6, fill=True)
zm801.text(59, 62, "HOME", 0)
print("Picture done.")

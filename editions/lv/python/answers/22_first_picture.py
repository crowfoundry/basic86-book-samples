# Māja ar jumtu, sauli un uzrakstu.
import zm801

zm801.screen()  # 160 x 100, viss melns
# y aug uz leju: zeme ir apakšā,
# tāpēc tai ir liels y
zm801.rect(0, 80, 160, 20, 2, fill=True)
zm801.rect(55, 50, 40, 30, 15, fill=True)
# jumts: divas līnijas, kas satiekas (75, 30)
zm801.line(55, 50, 75, 30, 6)
zm801.line(75, 30, 95, 50, 6)
zm801.circle(130, 20, 10, 6, fill=True)
zm801.text(59, 62, "MĀJA", 0)
print("Bilde gatava.")

# UZDEVUMS: Lēkājošā bumba
# PUNKTI: 15
# GRĀMATA: 32
# MĒRĶIS: Uzraksti klasi `Bumba` (x, y, dx, dy, rādiuss 4) ar `kusteties()` un
# `zimet()`. `kusteties()` atlec no 160 reiz 100 ekrāna malām: ja nākamā
# vieta izietu ārpus 4 līdz 155 platumā vai 4 līdz 95 uz leju, apgriez
# šo soli un saskaiti atlēcienu. Sāc pie (10, 10) ar soli (3, 2). Parādi
# 60 kadrus: notīri, pakustini, uzzīmē baltu rāmi ap ekrānu un oranžo
# bumbu, `show()`. Izvadi beigu vietu un atlēcienu skaitu.
# SAGAIDĀMS:
# Pēc 60 kadriem: x = 118, y = 58, atlecieni: 2
# BEIGAS
# Lēkājošā bumba
import zm801


class Bumba:
    def __init__(self, x, y, dx, dy):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.radiuss = 4
        self.atlecieni = 0

    def kusteties(self):
        # TODO: atlec no malām un saskaiti to.
        self.x += self.dx
        self.y += self.dy

    def zimet(self):
        zm801.circle(self.x, self.y, self.radiuss, 6, fill=True)


zm801.screen()
bumba = Bumba(10, 10, 3, 2)
for kadrs in range(60):
    bumba.kusteties()
    bumba.zimet()
    zm801.show()
# TODO: notīri pirms zīmēšanas, pieliec balto rāmi
# un izvadi vietu un atlēcienus.

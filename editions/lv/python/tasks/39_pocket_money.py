# UZDEVUMS: Kabatas naudas konts
# PUNKTI: 10
# GRĀMATA: 31
# MĒRĶIS: Uzraksti klasi `Konts` ar īpašnieku un atlikumu centos,
# `iemaksat(centi)`, `teret(centi)`, kas atsakās, ja naudas nepietiek,
# un `__str__`. Izspēlē nedēļu no sākuma faila.
# SAGAIDĀMS:
# Edgars: 500 c
# Edgars: 380 c
# Nepietiek: 400 c
# Edgars: 380 c
# Edgars: 630 c
# BEIGAS
# Edgara kabatas naudas konts
class Konts:
    def __init__(self, ipasnieks, atlikums=0):
        self.ipasnieks = ipasnieks
        self.atlikums = atlikums

    # TODO: iemaksat, teret (atsakās, ja naudas
    # nepietiek) un __str__.


konts = Konts("Edgars", 500)
print(konts)
konts.teret(120)
print(konts)
konts.teret(400)
print(konts)
konts.iemaksat(250)
print(konts)

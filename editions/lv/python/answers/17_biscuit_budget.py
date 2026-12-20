# Opcijas cepumi: veselai dienai vajag 3.
cepumi = 20
uz_dienu = 3
diena = 0

while cepumi >= uz_dienu:
    cepumi = cepumi - uz_dienu
    diena = diena + 1
    print(f"{diena}. diena: palika {cepumi}")

print(cepumi, "paliek nedēļas nogalei")

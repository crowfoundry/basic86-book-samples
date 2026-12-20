estantes = {"Arte en píxeles": 7, "Punto": 3,
            "El gato del faro": 12}
estantes["Dragones"] = 9
estantes["Arte en píxeles"] = 2
del estantes["El gato del faro"]
for titulo, estante in estantes.items():
    print(f"{titulo:<16}estante {estante}")

try:
    pris = int(textrad)
except ValueError as e:
    print("Inget pris:", e)
finally:
    print("Alltid")
raise ValueError("kex kan inte vara negativa")
assert medel([7]) == 7, "ett betyg"

# Den trasiga trappan.
for steg in range(1, 21):
    if steg == 13:
        continue  # trasigt: hoppa över
    if steg == 17:
        print()   # avsluta raden med steg
        print("Option sover på steg 17.")
        break     # sluta klättra
    print(steg, end=" ")

temps = [5, 3, 8, 6, 11, 9, 7]
print("Min:", min(temps), "max:", max(temps))
average = sum(temps) / len(temps)
print(f"Average: {average:.1f} degrees")
print("In order:", sorted(temps))
print("First three days:", temps[0:3])

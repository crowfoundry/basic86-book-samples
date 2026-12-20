import zm801

tris = zm801.image("digit3")
for rinda in tris:
    print(rinda)
print(len(tris), "rindas pa", len(tris[0]))
print("Pikselis x=4, y=3:", tris[3][4])
iedegti = sum(r.count("#") for r in tris)
print("Iedegti pikseļi:", iedegti)

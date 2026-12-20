import zm801

trois = zm801.image("digit3")
for rangee in trois:
    print(rangee)
print(len(trois), "rangées de", len(trois[0]))
print("Pixel x=4, y=3 :", trois[3][4])
allumes = sum(r.count("#") for r in trois)
print("Pixels allumés :", allumes)

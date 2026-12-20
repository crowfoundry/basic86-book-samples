def visa(buss, minuter, nu):
    if minuter < 1:
        return f"{buss:>3} nu"
    if minuter > 20:
        h, m = divmod(nu + minuter, 60)
        return f"{buss:>3} kl {h}:{m:02d}"
    return f"{buss:>3} om {minuter} min"

nu = 14 * 60 + 10
bussar = [(7, 4), (3, 0), (12, 25)]
for buss, minuter in bussar:
    print(visa(buss, minuter, nu))

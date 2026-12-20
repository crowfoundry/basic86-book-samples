def minet(zems, augsts, noslepums, reize=1):
    vidus = (zems + augsts) // 2
    print(f"{reize}. reize: {vidus}?", end=" ")
    if vidus == noslepums:
        print("Jā!")
        return reize
    if vidus < noslepums:
        print("Vairāk.")
        return minet(vidus + 1, augsts,
                     noslepums, reize + 1)
    print("Mazāk.")
    return minet(zems, vidus - 1,
                 noslepums, reize + 1)

print("Atrasts ar", minet(1, 100, 37),
      "minējumiem")

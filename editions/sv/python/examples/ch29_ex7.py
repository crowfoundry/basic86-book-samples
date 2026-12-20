def lagg_till(sak, pase=None):
    if pase is None:
        pase = []
    pase.append(sak)
    return pase

print(lagg_till("äpple"))
print(lagg_till("päron"))

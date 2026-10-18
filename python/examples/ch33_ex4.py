class TooHot(Exception):
    pass

def heat(degrees):
    if degrees > 100:
        why = f"{degrees} degrees in Room 14"
        raise TooHot(why)
    print("Kettle at", degrees, "degrees")

for degrees in [80, 120]:
    try:
        heat(degrees)
    except TooHot:
        print("Kettle off! Tell the Compiler.")
        raise

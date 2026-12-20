class TooHot(Exception):
    pass

def heat(degrees):
    if degrees > 212:
        why = f"{degrees} degrees in Room 14"
        raise TooHot(why)
    print("Kettle at", degrees, "degrees")

for degrees in [176, 248]:
    try:
        heat(degrees)
    except TooHot:
        print("Kettle off! Tell the Compiler.")
        raise

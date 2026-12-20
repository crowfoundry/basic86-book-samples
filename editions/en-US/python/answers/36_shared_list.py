# Two lists, not two tags on one list.
pia_list = ["yarn", "needles"]
# .copy() makes a new list: Edgar's own
edgar_list = pia_list.copy()
edgar_list.append("graph paper")

print("Pia:", ", ".join(pia_list))
print("Edgar:", ", ".join(edgar_list))
print("Same list?", edgar_list is pia_list)

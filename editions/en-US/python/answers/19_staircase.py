# The broken staircase.
for step in range(1, 21):
    if step == 13:
        continue  # broken: skip it
    if step == 17:
        print()   # end the line of steps
        print("Option is asleep on step 17.")
        break     # stop climbing
    print(step, end=" ")

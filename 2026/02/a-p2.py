program = "rybryb"

waypoints = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

counter = {}

for step in program:
    if step in counter:
        counter[step] += 1
    else:
        counter[step] = 1


# Rearranging the instruction

# newProgram = []
# while waypoints[headPointer] != step:
#     headPointer = (headPointer + 1) % len(waypoints)
# distance = min(abs(headPointer - tailPointer), len(waypoints) - abs(headPointer - tailPointer))
# res += distance
# tailPointer = headPointer
# headPointer = (headPointer + 1) % len(waypoints)
#
headPointer = 0
tailPointer = 1

for command in counter:
    print(command, counter[command])

# Calculating total distance

waypoints = "roygbv"
program = ""

with open("input.txt", "r") as f:
    program = f.read()

total_way = 0
actual_pos = 0

for char in program:
    pos = waypoints.find(char)
    if pos == -1:
        dif = 0
        pos = 0
    elif pos <= actual_pos:
        dif = len(waypoints) - actual_pos + pos
    else:
        dif = pos - actual_pos
    print(dif)
    actual_pos = pos
    total_way += dif

print(total_way)
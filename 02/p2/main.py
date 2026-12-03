from collections import Counter

waypoints = "roygbv"
program = "groovyyoyo"

with open("../p1/input.txt", "r") as f:
    program = f.read()

count = Counter(program).most_common()
total_dist = 0
dic = dict()

for elem in count:
    dic[elem[0]] = elem[1]

total_dist += 6 * dic["r"]
print(f"total_dist with r {total_dist}")
prev = "r"
for way in reversed(waypoints[1:]):
    if way in dic:
        dist = waypoints.find(way) - waypoints.find(prev)
        if dist < 0:
            dist = 6 + waypoints.find(way) - waypoints.find(prev)

        total_dist += dist + (dic[way] - 1) * 6
        print(f"==========={way}================")
        print(f"waypoints equation {dist}")
        print(f"6 jump count {dic[way] - 1}")
        print(f"total_dist with {way} {total_dist}")
        prev = way
        

print(total_dist)

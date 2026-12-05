def find_bottom(side, map, left, right, top_line):
    
    if len(map) > top_line + side:
        bottom_line = map[top_line + side]
        if bottom_line[left] == "#" and bottom_line[right] == "#":
            return 1
    return 0

def find_top_right(top_left, top_line, map):
    top_right = top_left + 1
    tree_count = 0
    if (len(map[top_line]) - top_left - 1) > 0:
        for char in map[top_line][- (len(map[top_line]) - top_left - 1):]:
            if char == "#":
                tree_count += find_bottom(top_right - top_left, map, top_left, top_right, top_line)
            top_right += 1
    return tree_count

with open("input.txt", "r") as f:
    map = f.read().splitlines()

# map = ["#...#",
#        ".....",
#        ".....",
#        ".....",
#        "#...#"]


top_line = 0
tree_count = 0

for line in map:
    top_left = 0
    for char in line:
        if char == "#":
            tree_count += find_top_right(top_left, top_line, map)
        top_left += 1
    top_line += 1


print(tree_count)
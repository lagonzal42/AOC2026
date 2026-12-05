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

def find_rotated_bottom(x_1, y_1, x_diff, y_diff, map):
    x_3 = x_1 - abs(y_diff)
    y_3 = y_1 + x_diff
    x_4 = x_3 + x_diff
    y_4 = y_3 + y_diff
    map_len = len(map)

    if y_3 < map_len and y_4 < map_len and \
        y_3 > y_1 and y_4 > y_1 and \
        x_3 >= 0 and x_3 < len(map[y_4]) and \
        x_4 >= 0 and x_4 < len(map[y_4]) and \
        map[y_3][x_3] == "#" and map[y_4][x_4] == "#":
        return 1
    
    return 0

def find_rotated(top_left, top_line, map):
    inspecting_line = top_line + 1
    square_count = 0
    
    if -(len(map) - top_line - 1) != 0:
        
        for line in map[-(len(map) - top_line - 1):]:
            x_pos = 0
            
            for char in line:
                if char == "#":
                    x_diff = x_pos - top_left
                    y_diff = inspecting_line - top_line
                    if (x_diff == y_diff and x_diff > 0) or x_diff != y_diff:
                        square_count += find_rotated_bottom(top_left, top_line, x_diff, y_diff, map)
                x_pos += 1
            inspecting_line += 1
    
    return square_count

with open("input.txt", "r") as f:
    map = f.read().splitlines()

# map = [".#...",
#        "....#",
#        ".....",
#        "#....",
#        "...#."]


top_line = 0
tree_count = 0

for line in map:
    top_left = 0
    for char in line:
        if char == "#":
            tree_count += find_top_right(top_left, top_line, map)
            tree_count += find_rotated(top_left, top_line, map)
        top_left += 1
    top_line += 1


print(tree_count)
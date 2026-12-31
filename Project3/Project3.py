# read into a map
with open('Project3/puzzle.txt', 'r') as f:
    map = f.readlines()

# remove any newlines
for i in range(0, len(map)):
    map[i] = map[i].removesuffix("\n")

# now go through all the spots and check for any squares (assume it's a valid map)
count = 0
for y in range(0, len(map) - 1):
    for x in range(0, len(map[0]) - 1):
        if map[y][x] == '#': # no point checking if we aren't a tree
            for s in range(1, min(len(map) - y, len(map[0]) - x)): # only check until the extents allow
                if map[y][x+s] == '#' and map[y+s][x] == '#' and map[y+s][x+s] == '#':
                    count += 1

print(count)
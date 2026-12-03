waypoints = "roygbv"
with open("input.txt", "r") as fd:
    instructions = fd.read().strip()
print(f"{waypoints}")
print(f"{instructions}")
cur_pos = 0
total_distance = 0
for idx, inst in enumerate(instructions):
    new_pos = waypoints.index(inst)
    if new_pos < cur_pos:
        dist = 5 - cur_pos  # distance to the end of waypoints
        dist += new_pos + 1  # distance from start
    elif new_pos == cur_pos:
        dist = 6
    else:
        dist = new_pos - cur_pos
    # print(f"Waypoint {idx} at: {waypoints.index(inst)}. Dist: {dist}")
    total_distance += dist
    cur_pos = new_pos
    dist = 0
print(f"Total distance: {total_distance}")

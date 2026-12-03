waypoints = "roygbv"
with open("input.txt", "r") as fd:
    instructions = fd.read().strip()
buckets = dict.fromkeys(waypoints, 0)
for inst in instructions:
    buckets[inst] += 1
maxed_instructions = ""
for i in range(1, len(buckets)):
    key = list(buckets.keys())[i]
    if buckets[key] != 0:
        maxed_instructions += f"{key * buckets[key]}"
instructions = "r" * buckets["r"] + maxed_instructions[::-1]
print(f"New instructions: {instructions}")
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

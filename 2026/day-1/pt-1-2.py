import math

elements = {}
with open("test.txt", "r") as fd:
    for el in fd.read().splitlines():
        if el not in elements:
            elements[el] = 1
        else:
            elements[el] += 1

freq = [int(k) for k, v in sorted(elements.items(), key=lambda item: item[1])][-3:]
least_freq = [int(k) for k, v in sorted(elements.items(), key=lambda item: item[1])][:3]

print(f"Most frequent: {math.prod(freq)}")
print(f"Least frequent: {math.prod(least_freq)}")

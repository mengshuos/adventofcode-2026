# Create a list from all the numbers, create a dictionary and add them to the
# dictionary.
# Go through the dictionary and save the 3 highest numbers, then multiply them
# to get the final answer.

from heapq import heapify, heappush, heappop

input = []
with open("day_1.txt") as f:
    for line in f:
        input.append(int(line[:-1]))

id_appearance = {}
for id in input:
    if id in id_appearance:
        id_appearance[id] += 1
    else:
        id_appearance[id] = 1

ids = list(id_appearance.keys())
top_3 = []
heapify(top_3)
heappush(top_3, (id_appearance[ids[0]], ids[0]))
heappush(top_3, (id_appearance[ids[1]], ids[1]))
heappush(top_3, (id_appearance[ids[2]], ids[2]))
print(top_3)
for id in ids[3:]:
    print((id_appearance[id], id))
    if id_appearance[id] > top_3[0][0]:
        heappop(top_3)
        heappush(top_3, (id_appearance[id], id))
    print(top_3)
print(top_3[0][1] * top_3[1][1] * top_3[2][1])

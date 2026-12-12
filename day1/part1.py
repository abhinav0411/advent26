from collections import defaultdict

l1 = []

while True:
    line = input()
    if not line:
        break
    l1.append(int(line))

dict1 = defaultdict(int)
for i in l1:
    dict1[i] += 1

sorted_dict = dict(sorted(dict1.items(), key=lambda x: x[1], reverse=True))
answer = 1
j = 0
for i in sorted_dict.keys():
    answer *= i
    j += 1
    if j == 3:
        break
print(answer)
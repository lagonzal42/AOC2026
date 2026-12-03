import sys
from collections import Counter

datafile = "../p1/input.txt"
dic = dict()

with open(datafile, "r") as f:
    data = f.read()
    data = data.splitlines()
    for line in data:
        if line in dic:
            dic[line] = dic[line] + 1
        else:
            dic[line] = 1

count = Counter(dic)
res = count.most_common()[-3:]
mult = 1
print(res)

for t in res:
    mult = mult * int(t[0])

print(mult)
    
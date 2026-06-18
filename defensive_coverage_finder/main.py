#!/usr/bin/python3
import csv

tt1 = 'Flying'
tt2 = 'Fighting'
typings = []

with open('../resources/typings_defensive.csv') as c:
    reader = csv.reader(c, delimiter=',', quotechar='|')
    for row in reader:
        w_float = [row[0], row[1]]
        for v in row[2:]:
            w_float.append(float(v))
        typings.append(w_float)
    c.close()

target = None
for t in typings:
    if tt1 in t and tt2 in t:
        target = t
        break

t_w_scores = []
for t in typings:
    score = 0
    for i in range(len(t[2:])):
        if t[i+2] < 1 and target[i+2] > 1:
            score += 1
    t_w_scores.append([t,score])
t_w_scores.sort(key=lambda x: x[1], reverse=True)

print('Target:')
print(target)
print()
print('Best Matches:')
for t in t_w_scores:
    print(t)
d1 = {'a': 10, 'b': 20}
d2 = {'b': 30, 'c': 40}

d3 = d1.copy()

for i in d2:
    if i in d3:
        d3[i] =d3[i]+ d2[i]
    else:
        d3[i] = d2[i]

print(d3)
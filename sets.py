sample_list = [1,2,3,4,10]
print(sample_list)

sample_set = set(sample_list)
print(sample_set)

A = {1,1,2,2,3,4,3,4,5,6,7}
print(A)

if 4 in sample_set:
    print("yes")
else:
    print("no")

B = set([])
B.add(6)
B.add(5)
B.add(3)
B.add(4)

print(B)

B.remove(4)
print(B)

B.discard(10)
print(B)

a={1,2,3,4,5,6,7}
b={6,7,8,9,10}

print(a.union(b))
print(a|b)

print(a.intersection(b))
print(a&b)

print(a.difference(b))
print(b-a)

print(a.symmetric_difference(b))
print(a^b)
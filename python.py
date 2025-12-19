f1 = frozenset({1, 2, 3})
f2 = frozenset({3, 4, 5})

print("f1 =", f1)
print("f2 =", f2)


print("copy:", f1.copy())


print("difference:", f1.difference(f2))
print("difference (operator):", f1 - f2)


print("intersection:", f1.intersection(f2))
print("intersection (operator):", f1 & f2)


print("isdisjoint:", f1.isdisjoint(frozenset({9})))


print("issubset:", frozenset({1}).issubset(f1))
print("<= :", frozenset({1}) <= f1)
print("<  :", frozenset({1}) < f1)


print("issuperset:", f1.issuperset({1}))
print(">= :", f1 >= frozenset({1}))
print(">  :", f1 > frozenset({1}))


print("sym diff:", f1.symmetric_difference(f2))
print("^ :", f1 ^ f2)


print("union:", f1.union(f2))
print("| :", f1 | f2)
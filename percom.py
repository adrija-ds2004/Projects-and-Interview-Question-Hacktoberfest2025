import itertools

lst = [1, 2, 3]

print("List:", lst)
print("Permutations:")
for p in itertools.permutations(lst):
    print(p)

print("\nCombinations (length 2):")
for c in itertools.combinations(lst, 2):
    print(c)

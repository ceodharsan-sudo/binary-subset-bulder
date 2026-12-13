items = ["A", "B", "C"]
n = len(items)
print("All Subsets:")
for i in range(2 ** n):
    subset = []
    for j in range(n):
        if (i >> j) & 1:
            subset.append(items[j])
    print(subset)
print("Total Subsets:", 2 ** n)
num = 5
bit = 1
print("Bit Value:", (num >> bit) & 1)
a = 5
b = 3
print("Bit Difference:", a ^ b)

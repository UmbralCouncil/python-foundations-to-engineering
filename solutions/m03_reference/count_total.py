# for: the sequence 1..n is known in advance, so range controls repetition.
n = 10
total = 0
for i in range(1, n + 1):
    total = total + i
print(f"total: {total}")
print(f"count: {n}")

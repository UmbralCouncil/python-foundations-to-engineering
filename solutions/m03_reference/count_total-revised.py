# while: repetition is governed by the changing counter; the increment
# i = i + 1 is the progress guarantee. Boundary case n = 1 (one iteration).
n = 1
total = 0
i = 1
while i <= n:
    total = total + i
    i = i + 1
print(f"total: {total}")
print(f"count: {n}")

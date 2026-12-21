# The wrong range endpoint is intentional. This program runs, but its total is wrong.
# Requirement: sum the integers from 1 to 10 inclusive, i.e. total: 55.
total = 0
for i in range(1, 10):
    total = total + i
print(f"total: {total}")

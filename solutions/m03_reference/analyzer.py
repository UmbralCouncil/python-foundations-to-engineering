text = "mississippi"
needle = "s"
matches = 0
for ch in text:
    if ch == needle:
        matches = matches + 1
print(f"text: {text}")
print(f"needle: {needle}")
print(f"matches: {matches}")
print(f"found: {'yes' if matches > 0 else 'no'}")

count = 2
count = 3
weight = 2.5
destination = "desk"
fragile = True
note = None
label = count
label = "three"

print(f"count: {count} ({type(count).__name__})")
print(f"weight: {weight} ({type(weight).__name__})")
print(f"destination: {destination} ({type(destination).__name__})")
print(f"fragile: {fragile} ({type(fragile).__name__})")
print(f"note: {note} ({type(note).__name__})")
# label rebound 3 (int) -> "three" (str); printed output does not need it,
# but the rebinding trace in prediction.md predicts it.

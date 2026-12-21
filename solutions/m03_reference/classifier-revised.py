name = "Sam"
age = 18
if age < 13:
    category = "child"
elif age < 18:
    category = "teen"
else:
    category = "adult"
access = "granted" if (name and age >= 18) else "denied"
guest = name or "guest"
print(f"name: {name}")
print(f"age: {age}")
print(f"category: {category}")
print(f"access: {access}")
print(f"guest: {guest}")

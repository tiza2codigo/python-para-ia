# Username generator
name = input("First name: ").strip().lower()
surname = input("Last name: ").strip().lower()
username = f"{name}_{surname}"
short = name[:3] + surname[:3]
print(f"Your username: {username}")
print(f"Short version: {short}")

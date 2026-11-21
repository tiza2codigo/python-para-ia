phones = {
    "Ana": "555-0101",
    "Leo": "555-0102",
    "Mia": "555-0103",
}
phones["Lucy"] = "555-0104"
print(phones["Mia"])
print(phones.get("Paul", "Not in your contacts"))
for name, phone in phones.items():
    print(f"{name}: {phone}")

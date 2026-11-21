phones = {
    "Ana": "600 000 001",
    "Leo": "600 000 002",
    "Marta": "600 000 003",
}
phones["Lucía"] = "600 000 004"
print(phones["Marta"])
print(phones.get("Pablo", "No está en la agenda"))
for name, phone in phones.items():
    print(f"{name}: {phone}")

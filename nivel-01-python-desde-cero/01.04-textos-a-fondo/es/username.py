# Generador de nombres de usuario
name = input("Nombre: ").strip().lower()
surname = input("Apellido: ").strip().lower()
username = f"{name}_{surname}"
short = name[:3] + surname[:3]
print(f"Tu usuario: {username}")
print(f"Versión corta: {short}")

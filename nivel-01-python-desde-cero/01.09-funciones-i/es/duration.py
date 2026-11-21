def format_duration(minutes):
    hours = minutes // 60
    rest = minutes % 60
    return f"{hours} h {rest} min"

print(format_duration(112))   # Órbita silenciosa
print(format_duration(95))    # Marea roja

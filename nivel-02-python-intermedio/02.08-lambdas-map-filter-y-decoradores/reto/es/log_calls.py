def log_calls(func):
    def wrapper(*args, **kwargs):
        print("Llamando a", func.__name__, "con", args, kwargs)
        return func(*args, **kwargs)
    return wrapper


@log_calls
def format_duration(minutes):
    hours = minutes // 60
    rest = minutes % 60
    return f"{hours} h {rest} min"


print(format_duration(112))
print(format_duration(minutes=95))
print(format_duration.__name__)

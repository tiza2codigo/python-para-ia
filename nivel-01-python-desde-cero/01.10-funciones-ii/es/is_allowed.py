def is_allowed(age, min_age):
    return age >= min_age

print(is_allowed(18, 18))
print(is_allowed(15, 18))
print(is_allowed(30, 12))

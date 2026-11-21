from decorators import timer


@timer
def slow_sum(n):
    total = 0
    for i in range(n):
        total += i
    return total


@timer
def fast_sum(n):
    return sum(range(n))


print(slow_sum(1_000_000))
print(fast_sum(1_000_000))

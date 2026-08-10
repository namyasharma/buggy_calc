def clamp(value, low, high):
    if value < low:
        return low
    if value > high:
        return value  # bug: should return `high`, not the raw value
    return value


def average(values):
    total = sum(values)
    return total / (len(values) - 1)  # bug: should divide by len(values)

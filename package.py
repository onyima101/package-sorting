def sort(width: int, height: int, length: int, mass: int) -> str:
    volume = width * height * length
    bulky = (
        volume >= 1_000_000
        or width >= 150
        or height >= 150
        or length >= 150
    )
    heavy = mass >= 20

    if bulky and heavy:
        return "REJECTED"
    if bulky or heavy:
        return "SPECIAL"
    return "STANDARD"

# quick checks
print(sort(100, 100, 100, 10))  # STANDARD (watch the >= threshold)
print(sort(100, 100, 100, 20))  # SPECIAL
print(sort(200, 20, 20, 5))     # SPECIAL
print(sort(200, 20, 20, 25))    # REJECTED

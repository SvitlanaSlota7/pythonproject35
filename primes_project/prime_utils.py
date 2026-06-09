import math


def is_prime(n: int) -> bool:
    """Повертає True, якщо n — просте число, і False в іншому випадку."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    # Оптимізований перебір до корня з n
    for i in range(5, int(math.sqrt(n)) + 1, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False
    return True
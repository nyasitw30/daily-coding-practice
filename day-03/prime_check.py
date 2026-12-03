"""Day 3: prime check (素数判断).

判断一个整数是否为素数（质数）。
素数是大于 1 且只有 1 和自身两个因数的自然数。
"""


def is_prime(n: int) -> bool:
    """Return True if n is a prime number, else False."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 2
    return True


def primes_up_to(limit: int) -> list[int]:
    """Return all prime numbers from 2 up to and including limit."""
    return [n for n in range(2, limit + 1) if is_prime(n)]


if __name__ == "__main__":
    # 自测
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(97) is True
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(-7) is False
    assert is_prime(4) is False
    assert is_prime(9) is False
    assert is_prime(100) is False
    assert primes_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    print("All tests passed.")
    print(primes_up_to(30))

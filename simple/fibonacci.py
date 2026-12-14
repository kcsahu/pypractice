from functools import lru_cache

"""Return the nth Fibonacci number, with F(0) = 0 and F(1) = 1."""

## It will fail with value n >= 1000
@lru_cache(10000)
def fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError('n must be non-negative')
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

@lru_cache(1000)
def fibonacci_loop(n: int) -> int:
    if n < 0:
        raise ValueError('n must be non-negative')
    cur, prev = 1, 0
    for _ in range(n):
        prev, cur = cur, cur + prev
    return prev

def fibonacci_series(n: int)-> list[int]:
    if n < 0:
        raise ValueError('n must be non-negative')
    res = []
    cur, prev = 1, 0
    res.append(prev)
    for _ in range(n):
        prev, cur = cur, prev + cur
        res.append(prev)
    return res

if __name__ == "__main__":
    val = fibonacci(6)
    print(val)
    val = fibonacci_loop(6)
    print(val)
    print(fibonacci_series(6))


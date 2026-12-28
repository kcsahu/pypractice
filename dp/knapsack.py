import numpy as np

def knapsack(values: list, capacity: int, wts: list) -> int:
    if len(values) != len(wts):
        raise ValueError('length of values and wts should match')
    dp = np.zeros(capacity + 1, dtype=np.int32)
    for ind, value in enumerate(values):
        for w in range(capacity, wts[ind] - 1, -1):
            dp[w] = max(dp[w], value + dp[w - wts[ind]])
    return int(dp[capacity])


if __name__ == "__main__":
    res = knapsack([1, 8, 22, 28, 18], 11, [1, 3, 6, 7, 5])
    print(res)
    assert res == 40

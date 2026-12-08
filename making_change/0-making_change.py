#!/usr/bin/python3
"""
Module for the making change problem.
"""


def makeChange(coins, total):
    """
    Determine the fewest number of coins needed to meet a given total.

    Args:
        coins (list): values of the coins available (infinite supply each).
        total (int): the amount to reach.

    Returns:
        int: fewest number of coins needed to meet total,
             0 if total is 0 or less,
             -1 if total cannot be met by any combination of coins.
    """
    if total <= 0:
        return 0

    # dp[a] = fewest coins needed to make amount a
    # total + 1 acts as "infinity" (impossible to need that many coins)
    INF = total + 1
    dp = [0] + [INF] * total

    for coin in coins:
        for amount in range(coin, total + 1):
            if dp[amount - coin] + 1 < dp[amount]:
                dp[amount] = dp[amount - coin] + 1

    return dp[total] if dp[total] != INF else -1

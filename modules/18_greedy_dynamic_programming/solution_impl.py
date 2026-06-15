"""Reference implementation for Greedy and Dynamic Programming."""

def fractional_knapsack(items, capacity):
    sorted_items = sorted(items, key=lambda x: x[0] / x[1], reverse=True)
    total_value = 0.0
    current_weight = 0
    for value, weight in sorted_items:
        if current_weight + weight <= capacity:
            current_weight += weight
            total_value += value
        else:
            remaining = capacity - current_weight
            total_value += value * (remaining / weight)
            break
    return total_value


def coin_change(coins, amount):
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    for coin in coins:
        for i in range(coin, amount + 1):
            if dp[i - coin] + 1 < dp[i]:
                dp[i] = dp[i - coin] + 1
    return dp[amount] if dp[amount] != float("inf") else -1

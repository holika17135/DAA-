
def coin_change(coins, amount):
    # Create a DP array
    dp = [float('inf')] * (amount + 1)

    # Base case: 0 coins are needed to make amount 0
    dp[0] = 0

    # Calculate minimum coins for each amount
    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin:
                dp[i] = min(dp[i], dp[i - coin] + 1)

    # Check whether the amount can be formed
    if dp[amount] == float('inf'):
        return -1

    return dp[amount]


# Main program
coins = [1, 4, 6]
amount = 8

result = coin_change(coins, amount)

print("Coins:", coins)
print("Amount:", amount)
print("Minimum number of coins:", result)

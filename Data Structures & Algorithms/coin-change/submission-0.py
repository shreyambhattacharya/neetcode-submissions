class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        DP = [float('inf')] * (amount+1)
        DP[0] = 0

        for i in range(1, amount+1):
            for coin in coins:
                if coin <= i:     
                    DP[i] = min(DP[i], 1 + DP[i-coin])
        
        if DP[amount] != float('inf'):
            return DP[amount]
        else:
            return -1
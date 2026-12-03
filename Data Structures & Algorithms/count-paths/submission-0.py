class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        DP = grid = [[0 for _ in range(n)] for _ in range(m)]
        for i in range(0, m):
            DP[i][0] = 1
        for j in range(0, n):
            DP[0][j] = 1
        for i in range(1, m):
            for j in range(1, n):
                DP[i][j] = DP[i-1][j] + DP[i][j-1]
        
        return DP[m-1][n-1]
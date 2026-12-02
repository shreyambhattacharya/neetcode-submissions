class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        w1 = len(word1)
        w2 = len(word2)

        DP = [[0 for _ in range(w2+1)] for _ in range(w1+1)]
        
        for i in range(1, w1+1):
            DP[i][0] = i
        for j in range(1, w2+1):
            DP[0][j] = j
        
        for i in range(1, w1+1):
            for j in range(1, w2+1):
                if word1[i-1] == word2[j-1]:
                    DP[i][j] = DP[i-1][j-1]
                else:
                    DP[i][j] = 1 + min(DP[i-1][j-1], DP[i-1][j], DP[i][j-1])
        
        return DP[w1][w2]
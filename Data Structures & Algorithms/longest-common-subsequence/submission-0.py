class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        t1 = len(text1)
        t2 = len(text2)
        
        maxLengths = [[0 for _ in range(t2 + 1)] for _ in range(t1 + 1)]

        maxLength = 0
        for i in range(1, t1+1):
            for j in range(1, t2+1):
                if text1[i-1] == text2[j-1]:
                    maxLengths[i][j] = maxLengths[i-1][j-1] + 1
                elif text1[i-1] != text2[j-1]:
                    maxLengths[i][j] = max(maxLengths[i-1][j], maxLengths[i][j-1])
                maxLength = max(maxLength, maxLengths[i][j])
        return maxLength
            
class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        #DP[i] = ways to make t[i] from characters in s

        nt = len(t)
        ns = len(s)
        DP = [0] * (nt+1)
        DP[0] = 1

        i = 0
        for char in s:
            for i in range(nt-1, -1, -1):
                if t[i] == char:
                    DP[i+1] += DP[i]
                    
        
        return DP[-1]
                    


    """
    cacaat - 5
    DP[0] = 1
    DP[1] = 2
    DP[2] = 5
    DP[3] = 5

    obbbby - 6         obby
    DP[0] = 1
    DP[1] = 1
    DP[2] = 1 -> 2 
    DP[3] = 1


    
    """
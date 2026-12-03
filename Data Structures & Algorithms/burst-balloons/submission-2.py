class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        #DP[i][j] is max value after bursting balloons i through j
        nums = [1] + nums + [1]
        n = len(nums)
        DP = [[-1 for _ in range(n)] for _ in range(n)]
        
        def findMax(i, j):
            if i > j:
                return 0
            if DP[i][j] != -1:
                return DP[i][j]
            
            DP[i][j] = 0
            for k in range(i, j+1):
                total = nums[i-1]*nums[k]*nums[j+1] + findMax(i, k-1) + findMax(k+1, j)
                DP[i][j] = max(DP[i][j], total) 
            return DP[i][j]
        
        return findMax(1, n-2)
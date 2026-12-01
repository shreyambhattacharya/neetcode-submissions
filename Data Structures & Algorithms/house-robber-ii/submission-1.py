class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0
        if n == 1:
            return nums[0]
        
        DP1 = [-1] * n
        DP1[0] = nums[0]
        DP1[1] = max(nums[0], nums[1])
        for i in range(2, n-1):
            DP1[i] = max(nums[i] + DP1[i-2], DP1[i-1])

        DP2 = [-1] * n
        DP2[0] = 0
        DP2[1] = nums[1]
        for i in range(2, n):
            DP2[i] = max(nums[i] + DP2[i-2], DP2[i-1])
        
        return max(DP1[n-2], DP2[n-1])
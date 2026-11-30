class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0
        if n == 1:
            return nums[0] 
        
        prevMaxes = [-1] * n
        prevMaxes[0] = nums[0]
        prevMaxes[1] = max(nums[0], nums[1])
        maxMoney = prevMaxes[1]
        currMoney = 0
        for i in range(2, n):
            currMoney = nums[i] + prevMaxes[i-2]
            maxMoney = max(maxMoney, currMoney)
            prevMaxes[i] = maxMoney
        
        return maxMoney
        


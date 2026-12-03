class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        largest = nums[0]
        curr = nums[0]
        for i in range(1, len(nums)):
            curr = max(nums[i], curr + nums[i])
            largest = max(largest, curr)
        
        return largest
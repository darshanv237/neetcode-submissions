class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if len(nums)<=0:
            return nums
        maxSum=nums[0]
        currSum=0

        for n in nums:
            currSum=max(currSum,0)
            currSum+=n
            maxSum=max(maxSum,currSum)

        return maxSum

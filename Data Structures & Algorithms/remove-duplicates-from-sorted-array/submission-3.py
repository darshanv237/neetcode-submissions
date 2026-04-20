class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        i=0
        j=i+1
        while j<len(nums)-1:
            if i==j:
                j=j+1
            if nums[i]==nums[j]:
                j=j+1
                continue
            i=i+1
            nums[i]=nums[j]
        if j<=len(nums)-1 and nums[i]!=nums[j]:
            i=i+1
            nums[i]=nums[j]
        return i+1

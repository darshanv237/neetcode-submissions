class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        i=0
        while i<len(nums):
            nums[i]=nums[i]**2
            i+=1
        i=0
        j=len(nums)-1
        finalnums=[]
        while i<=j:
            if nums[i]>nums[j]:
                finalnums.append(nums[i])
                i+=1
            else:
                finalnums.append(nums[j])
                j-=1 
        # print("final:",finalnums)
        i=0
        j=len(nums)-1
        while i<=j:
            temp=finalnums[i]
            finalnums[i]=finalnums[j]
            finalnums[j]=temp
            i+=1
            j-=1

        return finalnums

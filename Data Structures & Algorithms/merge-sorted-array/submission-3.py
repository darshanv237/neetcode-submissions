class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        nums3=[]
        i,j=m-1,n-1
        last=m+n-1

        if m==0:
            nums1[:]=nums2
        elif n==0:
            return
        while i>=0 and j>=0:
            if nums1[i]>nums2[j]:
                nums1[last]=nums1[i]
                i-=1
            else:
                nums1[last]=nums2[j]
                j-=1
            last=last-1
        while last>=0 and i>=0:
            nums1[last]=nums1[i]
            i-=1
            last-=1
        while last>=0 and j>=0:
            nums1[last]=nums2[j]
            j-=1
            last-=1
        
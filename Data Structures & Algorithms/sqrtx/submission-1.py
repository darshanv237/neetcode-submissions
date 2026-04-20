class Solution:
    def mySqrt(self, x: int) -> int:
        low,high = 0,x
        mid=-1
        while low<=high:
            mid = (high+low)//2
            if mid*mid == x:
                return mid
            elif mid*mid>x:
                high=mid-1
            else:
                low=mid+1
        if mid*mid > x:
            return mid-1
        return mid
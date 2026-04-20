class Solution:
    def reverseString(self, s: List[str]) -> None:
        temp=[]
        for c in s:
            temp.append(c)
        for i in range(0,len(temp)):
            s[i]=temp.pop()
        
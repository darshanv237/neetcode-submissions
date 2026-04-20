import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        res = re.sub(r'[^a-zA-Z0-9]', '', s)
        lowercase=res.lower()
        
        i,j=0, len(lowercase)-1
        print(j)
        while i<j:
            if lowercase[i]!=lowercase[j]:
                return False
            i=i+1
            j=j-1
        return True
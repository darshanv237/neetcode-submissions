import re
class Solution:
    def isalphanum(self,c):
        return c.isalnum()
    def isPalindrome(self, s: str) -> bool:
        # res = re.sub(r'[^a-zA-Z0-9]', '', s)
        # lowercase=res.lower()
        
        l,r=0, len(s)-1
        while l<r:
            while l<r and not self.isalphanum(s[l]):
                l=l+1
            while r > l and not self.isalphanum(s[r]):
                r=r-1
            if s[l].lower()!=s[r].lower():
                return False
            l,r=l+1,r-1
        return True
class Solution:
    def isValid(self, s: str) -> bool:
        brackets={
            ')':'(',
            ']':'[',
            '}':'{'
        }
        l=[]
        isValid = False
        for i in range(0,len(s)):
            isValid = False
            if s[i] in ['(','{','[']:
                l.append(s[i])
            else:
                if len(l)>0 and l[len(l)-1]==brackets[s[i]]:
                    isValid = True
                    l.pop()
                else:
                    isValid = False
                    break
        
        if len(l)>0:
            return False
        return isValid


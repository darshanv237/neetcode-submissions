# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        curr=head
        l1=[]
        isPallindrome=False
        while curr:
            l1.append(curr.val)
            curr = curr.next
        
        if len(l1)>0:
            i=0
            j=len(l1)-1
            while i<len(l1)/2:
                if l1[i]==l1[j]:
                    isPallindrome = True
                else:
                    isPallindrome=False
                    break
                i=i+1
                j=j-1
            return isPallindrome


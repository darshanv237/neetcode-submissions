# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class ListNode:
    def __init__(self,val=0,next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        current = head
        if current == None or current.next == None:
            return current
        prev = None
        nextlink = None
        while current!=None:
            prev = current
            current = current.next
            prev.next=nextlink
            nextlink = prev
        return prev
        
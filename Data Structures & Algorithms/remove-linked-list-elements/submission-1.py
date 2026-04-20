# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        if head is None:
            return head
        if head.val == val:
            head = head.next
        current, prev = head, None
        while current is not None:
            if current.val == val:
                current = current.next
                if prev !=None:
                    prev.next = current
                else:
                    return None
            else:
                prev = current
                current = current.next
        return head
        
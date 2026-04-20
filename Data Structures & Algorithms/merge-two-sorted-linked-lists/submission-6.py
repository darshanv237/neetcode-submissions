# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None:
            return list2
        elif list2 is None:
            return list1
        head = list1
        prev,curr=None,list1
        while curr!=None and list2!=None:
            if curr.val>list2.val:
                anode=ListNode(list2.val)
                if prev != None:
                    prev.next = anode
                else:
                    head = anode
                anode.next=curr
                prev=anode
                list2=list2.next
            else:
                prev = curr
                curr=curr.next
        if list2:
            prev.next = list2
        return head
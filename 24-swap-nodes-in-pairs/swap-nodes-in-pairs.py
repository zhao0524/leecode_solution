# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        if head == None:
            return head
        curr = head
        prev = None
        if head.next:
            head = head.next

        first = None

        while curr:
            if curr.next:
                prev_head = first
                first = curr
                second = curr.next
            else:
                return head
            
            if second.next:
                first.next = second.next
                second.next = first
                if prev_head:
                    prev_head.next = second
            else:
                first.next = None
                second.next = first
                if prev_head:
                    prev_head.next = second
            curr = curr.next
        
        return head

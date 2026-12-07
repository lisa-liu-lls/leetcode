# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        g = ListNode()
        s = ListNode()
        small = s
        g_or_e = g
        while head:
            if head.val < x:
                small.next = head
                small = small.next
            else:
                g_or_e.next = head
                g_or_e = g_or_e.next
            head = head.next
        g_or_e.next = None
        small.next = g.next
        return s.next


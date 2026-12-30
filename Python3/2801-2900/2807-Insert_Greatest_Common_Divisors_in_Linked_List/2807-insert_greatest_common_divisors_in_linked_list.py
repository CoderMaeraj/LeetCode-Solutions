# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

from math import gcd
from typing import Optional
class Solution:

    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head.next == None:
            return head
        prev = head
        curr = head.next
        while(curr):
            prev.next = ListNode(gcd(prev.val,curr.val))
            prev.next.next = curr
            
            prev = curr
            curr = curr.next

        return head
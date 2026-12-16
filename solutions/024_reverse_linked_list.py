"""Reverse Linked List | Iterative pointer reversal | O(n), O(1)."""
class ListNode:
 def __init__(self,val=0,next=None): self.val,self.next=val,next
class Solution:
 def reverseList(self,head):
  prev=None
  while head:
   nxt=head.next; head.next=prev; prev=head; head=nxt
  return prev
if __name__=="__main__":
 h=ListNode(1,ListNode(2,ListNode(3))); h=Solution().reverseList(h); assert [h.val,h.next.val,h.next.next.val]==[3,2,1]; print("024 OK")

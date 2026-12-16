"""Remove Nth Node From End | Two pointers with gap | O(n), O(1)."""
class ListNode:
 def __init__(self,val=0,next=None): self.val,self.next=val,next
class Solution:
 def removeNthFromEnd(self,head,n):
  dummy=ListNode(0,head); slow=fast=dummy
  for _ in range(n): fast=fast.next
  while fast.next: slow,fast=slow.next,fast.next
  slow.next=slow.next.next
  return dummy.next
if __name__=="__main__":
 h=ListNode(1,ListNode(2,ListNode(3))); h=Solution().removeNthFromEnd(h,2); assert [h.val,h.next.val]==[1,3]; print("027 OK")

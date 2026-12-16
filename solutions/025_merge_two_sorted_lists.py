"""Merge Two Sorted Lists | Dummy head | O(n+m), O(1) extra."""
class ListNode:
 def __init__(self,val=0,next=None): self.val,self.next=val,next
class Solution:
 def mergeTwoLists(self,a,b):
  dummy=tail=ListNode()
  while a and b:
   if a.val<=b.val: tail.next,a=a,a.next
   else: tail.next,b=b,b.next
   tail=tail.next
  tail.next=a or b
  return dummy.next
if __name__=="__main__":
 a=ListNode(1,ListNode(2)); b=ListNode(1,ListNode(3)); h=Solution().mergeTwoLists(a,b); out=[]
 while h: out.append(h.val); h=h.next
 assert out==[1,1,2,3]; print("025 OK")

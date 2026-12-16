"""Linked List Cycle | Floyd slow/fast pointers | O(n), O(1)."""
class Solution:
 def hasCycle(self,head):
  slow=fast=head
  while fast and fast.next:
   slow,fast=slow.next,fast.next.next
   if slow is fast: return True
  return False
if __name__=="__main__":
 class N: 
  def __init__(self): self.next=None
 a,b=N(),N(); a.next=b; b.next=a; assert Solution().hasCycle(a); print("026 OK")

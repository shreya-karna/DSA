"""Binary Tree Level Order Traversal | BFS | O(n) time and space."""
from collections import deque
class Solution:
 def levelOrder(self,root):
  if not root: return []
  q=deque([root]); out=[]
  while q:
   level=[]
   for _ in range(len(q)):
    x=q.popleft(); level.append(x.val)
    if x.left: q.append(x.left)
    if x.right: q.append(x.right)
   out.append(level)
  return out
if __name__=="__main__":
 class N:
  def __init__(self,v,l=None,r=None): self.val,self.left,self.right=v,l,r
 assert Solution().levelOrder(N(3,N(9),N(20,N(15),N(7))))==[[3],[9,20],[15,7]]; print("031 OK")

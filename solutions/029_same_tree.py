"""Same Tree | Recursive structure/value comparison | O(n), O(height)."""
class Solution:
 def isSameTree(self,p,q):
  if not p or not q: return p is q
  return p.val==q.val and self.isSameTree(p.left,q.left) and self.isSameTree(p.right,q.right)
if __name__=="__main__":
 class N:
  def __init__(self,v): self.val,self.left,self.right=v,None,None
 assert Solution().isSameTree(N(1),N(1)); print("029 OK")

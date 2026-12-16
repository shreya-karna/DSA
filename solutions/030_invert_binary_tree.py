"""Invert Binary Tree | Swap subtrees recursively | O(n), O(height)."""
class Solution:
 def invertTree(self,root):
  if root: root.left,root.right=self.invertTree(root.right),self.invertTree(root.left)
  return root
if __name__=="__main__":
 class N:
  def __init__(self,v,l=None,r=None): self.val,self.left,self.right=v,l,r
 x=N(4,N(2),N(7)); Solution().invertTree(x); assert (x.left.val,x.right.val)==(7,2); print("030 OK")

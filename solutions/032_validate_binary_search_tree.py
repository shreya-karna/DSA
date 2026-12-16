"""Validate BST | Recursive exclusive bounds | O(n), O(height)."""
class Solution:
 def isValidBST(self,root):
  def valid(x,lo,hi):
   if not x: return True
   if not lo<x.val<hi: return False
   return valid(x.left,lo,x.val) and valid(x.right,x.val,hi)
  return valid(root,float("-inf"),float("inf"))
if __name__=="__main__":
 class N:
  def __init__(self,v,l=None,r=None): self.val,self.left,self.right=v,l,r
 assert Solution().isValidBST(N(2,N(1),N(3))); assert not Solution().isValidBST(N(5,N(1),N(4,N(3),N(6)))); print("032 OK")

"""Kth Smallest BST | Iterative inorder traversal | O(height+k), O(height)."""
class Solution:
 def kthSmallest(self,root,k):
  st=[]
  while root or st:
   while root: st.append(root); root=root.left
   root=st.pop(); k-=1
   if k==0: return root.val
   root=root.right
  raise ValueError("k exceeds node count")
if __name__=="__main__":
 class N:
  def __init__(self,v,l=None,r=None): self.val,self.left,self.right=v,l,r
 assert Solution().kthSmallest(N(3,N(1,None,N(2)),N(4)),1)==1; print("033 OK")

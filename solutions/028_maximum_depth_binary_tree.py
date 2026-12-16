"""Maximum Depth of Binary Tree | DFS | O(n), O(height) recursion."""
class TreeNode:
 def __init__(self,val=0,left=None,right=None): self.val,self.left,self.right=val,left,right
class Solution:
 def maxDepth(self,root): return 0 if not root else 1+max(self.maxDepth(root.left),self.maxDepth(root.right))
if __name__=="__main__": assert Solution().maxDepth(TreeNode(3,TreeNode(9),TreeNode(20,TreeNode(15),TreeNode(7))))==3; print("028 OK")

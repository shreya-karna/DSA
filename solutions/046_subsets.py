"""Subsets | Include/exclude backtracking | O(n*2^n) output time."""
class Solution:
 def subsets(self,nums):
  out=[]
  def dfs(i,path):
   if i==len(nums): out.append(path[:]); return
   dfs(i+1,path); path.append(nums[i]); dfs(i+1,path); path.pop()
  dfs(0,[]); return out
if __name__=="__main__": assert len(Solution().subsets([1,2,3]))==8; print("046 OK")

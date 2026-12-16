"""Permutations | Backtracking + used flags | O(n*n!) time."""
class Solution:
 def permute(self,nums):
  out=[]; path=[]; used=[False]*len(nums)
  def dfs():
   if len(path)==len(nums): out.append(path[:]); return
   for i,x in enumerate(nums):
    if not used[i]:
     used[i]=True; path.append(x); dfs(); path.pop(); used[i]=False
  dfs(); return out
if __name__=="__main__": assert len(Solution().permute([1,2,3]))==6; print("047 OK")

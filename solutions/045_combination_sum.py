"""Combination Sum | Backtracking with candidate reuse | Exponential output-sensitive."""
class Solution:
 def combinationSum(self,candidates,target):
  ans=[]; candidates=sorted(set(candidates))
  def dfs(start,left,path):
   if left==0: ans.append(path[:]); return
   for i in range(start,len(candidates)):
    x=candidates[i]
    if x>left: break
    path.append(x); dfs(i,left-x,path); path.pop()
  dfs(0,target,[]); return ans
if __name__=="__main__": assert sorted(map(tuple,Solution().combinationSum([2,3,6,7],7)))==[(2,2,3),(7,)]; print("045 OK")

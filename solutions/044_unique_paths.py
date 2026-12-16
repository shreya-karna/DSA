"""Unique Paths | One-dimensional grid DP | O(m*n) time, O(n) space."""
class Solution:
 def uniquePaths(self,m,n):
  dp=[1]*n
  for _ in range(1,m):
   for c in range(1,n): dp[c]+=dp[c-1]
  return dp[-1]
if __name__=="__main__": assert Solution().uniquePaths(3,7)==28; print("044 OK")

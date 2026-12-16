"""Climbing Stairs | Fibonacci DP | O(n) time, O(1) space."""
class Solution:
 def climbStairs(self,n):
  a,b=1,1
  for _ in range(n): a,b=b,a+b
  return a
if __name__=="__main__": assert Solution().climbStairs(2)==2 and Solution().climbStairs(3)==3; print("039 OK")

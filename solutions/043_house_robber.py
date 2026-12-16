"""House Robber | Rolling DP | O(n) time, O(1) space."""
class Solution:
 def rob(self,nums):
  a=b=0
  for x in nums: a,b=b,max(b,a+x)
  return b
if __name__=="__main__": assert Solution().rob([1,2,3,1])==4; print("043 OK")

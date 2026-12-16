"""Maximum Product Subarray | Track max/min | O(n), O(1)."""
class Solution:
 def maxProduct(self, nums):
  hi=lo=ans=nums[0]
  for x in nums[1:]:
   if x<0: hi,lo=lo,hi
   hi,lo=max(x,hi*x),min(x,lo*x); ans=max(ans,hi)
  return ans
if __name__=="__main__": assert Solution().maxProduct([2,3,-2,4])==6; print("006 OK")

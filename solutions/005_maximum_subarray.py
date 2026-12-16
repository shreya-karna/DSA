"""Maximum Subarray | Kadane | O(n) time, O(1) space."""
class Solution:
 def maxSubArray(self, nums):
  cur=best=nums[0]
  for x in nums[1:]: cur=max(x,cur+x); best=max(best,cur)
  return best
if __name__=="__main__": assert Solution().maxSubArray([-2,1,-3,4,-1,2,1,-5,4])==6; print("005 OK")

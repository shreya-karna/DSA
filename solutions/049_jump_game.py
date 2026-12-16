"""Jump Game | Greedy farthest reachable index | O(n), O(1)."""
class Solution:
 def canJump(self,nums):
  far=0
  for i,j in enumerate(nums):
   if i>far: return False
   far=max(far,i+j)
   if far>=len(nums)-1: return True
  return True
if __name__=="__main__": assert Solution().canJump([2,3,1,1,4]); assert not Solution().canJump([3,2,1,0,4]); print("049 OK")

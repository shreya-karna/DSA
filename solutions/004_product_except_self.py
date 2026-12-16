"""Product Except Self | Prefix/suffix products | O(n), O(1) extra."""
class Solution:
 def productExceptSelf(self, nums):
  out=[1]*len(nums); p=1
  for i,x in enumerate(nums): out[i]=p; p*=x
  p=1
  for i in range(len(nums)-1,-1,-1): out[i]*=p; p*=nums[i]
  return out
if __name__=="__main__": assert Solution().productExceptSelf([1,2,3,4])==[24,12,8,6]; print("004 OK")

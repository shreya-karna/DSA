"""3Sum | Sort + two pointers | O(n^2), O(1) extra (excluding sort/output)."""
class Solution:
 def threeSum(self, nums):
  nums.sort(); out=[]
  for i in range(len(nums)-2):
   if i and nums[i]==nums[i-1]: continue
   l,r=i+1,len(nums)-1
   while l<r:
    s=nums[i]+nums[l]+nums[r]
    if s<0: l+=1
    elif s>0: r-=1
    else:
     out.append([nums[i],nums[l],nums[r]]); l+=1; r-=1
     while l<r and nums[l]==nums[l-1]: l+=1
     while l<r and nums[r]==nums[r+1]: r-=1
  return out
if __name__=="__main__": assert Solution().threeSum([-1,0,1,2,-1,-4])==[[-1,-1,2],[-1,0,1]]; print("007 OK")

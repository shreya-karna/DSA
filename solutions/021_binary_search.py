"""Binary Search | Sorted array | O(log n), O(1)."""
class Solution:
 def search(self,nums,target):
  l,r=0,len(nums)-1
  while l<=r:
   m=(l+r)//2
   if nums[m]==target: return m
   if nums[m]<target: l=m+1
   else: r=m-1
  return -1
if __name__=="__main__": assert Solution().search([-1,0,3,5,9,12],9)==4; print("021 OK")

"""Find Minimum in Rotated Sorted Array | Binary search | O(log n)."""
class Solution:
 def findMin(self,a):
  l,r=0,len(a)-1
  while l<r:
   m=(l+r)//2
   if a[m]>a[r]: l=m+1
   else: r=m
  return a[l]
if __name__=="__main__": assert Solution().findMin([3,4,5,1,2])==1; print("023 OK")

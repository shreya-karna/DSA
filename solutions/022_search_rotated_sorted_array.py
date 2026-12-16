"""Search Rotated Sorted Array | Binary search on sorted half | O(log n)."""
class Solution:
 def search(self,a,t):
  l,r=0,len(a)-1
  while l<=r:
   m=(l+r)//2
   if a[m]==t: return m
   if a[l]<=a[m]:
    if a[l]<=t<a[m]: r=m-1
    else: l=m+1
   else:
    if a[m]<t<=a[r]: l=m+1
    else: r=m-1
  return -1
if __name__=="__main__": assert Solution().search([4,5,6,7,0,1,2],0)==4; print("022 OK")

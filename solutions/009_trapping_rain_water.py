"""Trapping Rain Water | Two pointers + maxima | O(n), O(1)."""
class Solution:
 def trap(self,h):
  l,r,lm,rm,ans=0,len(h)-1,0,0,0
  while l<r:
   if h[l]<=h[r]: lm=max(lm,h[l]); ans+=lm-h[l]; l+=1
   else: rm=max(rm,h[r]); ans+=rm-h[r]; r-=1
  return ans
if __name__=="__main__": assert Solution().trap([0,1,0,2,1,0,1,3,2,1,2,1])==6; print("009 OK")

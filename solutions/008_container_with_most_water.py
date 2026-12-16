"""Container With Most Water | Two pointers | O(n), O(1)."""
class Solution:
 def maxArea(self, height):
  l,r,b=0,len(height)-1,0
  while l<r:
   b=max(b,(r-l)*min(height[l],height[r]))
   if height[l]<height[r]: l+=1
   else: r-=1
  return b
if __name__=="__main__": assert Solution().maxArea([1,8,6,2,5,4,8,3,7])==49; print("008 OK")

"""Longest Consecutive Sequence | Hash set starts | O(n) expected."""
class Solution:
 def longestConsecutive(self,nums):
  s=set(nums); best=0
  for x in s:
   if x-1 not in s:
    y=x
    while y in s: y+=1
    best=max(best,y-x)
  return best
if __name__=="__main__": assert Solution().longestConsecutive([100,4,200,1,3,2])==4; print("013 OK")

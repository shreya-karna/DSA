"""Longest Increasing Subsequence | Patience sorting + binary search | O(n log n)."""
from bisect import bisect_left
class Solution:
 def lengthOfLIS(self,nums):
  tails=[]
  for x in nums:
   i=bisect_left(tails,x)
   if i==len(tails): tails.append(x)
   else: tails[i]=x
  return len(tails)
if __name__=="__main__": assert Solution().lengthOfLIS([10,9,2,5,3,7,101,18])==4; print("041 OK")

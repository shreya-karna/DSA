"""Longest Substring Without Repeating Characters | Sliding window | O(n)."""
class Solution:
 def lengthOfLongestSubstring(self,s):
  last={}; left=best=0
  for right,ch in enumerate(s):
   if ch in last and last[ch]>=left: left=last[ch]+1
   last[ch]=right; best=max(best,right-left+1)
  return best
if __name__=="__main__": assert Solution().lengthOfLongestSubstring("abcabcbb")==3; print("015 OK")

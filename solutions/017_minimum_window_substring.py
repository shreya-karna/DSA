"""Minimum Window Substring | Sliding window | O(|s|+|t|)."""
from collections import Counter
class Solution:
 def minWindow(self,s,t):
  if not s or not t: return ""
  need=Counter(t); have=0; required=len(need); win=Counter()
  left=0; best=(float("inf"),0,0)
  for right,ch in enumerate(s):
   win[ch]+=1
   if ch in need and win[ch]==need[ch]: have+=1
   while have==required:
    if right-left+1<best[0]: best=(right-left+1,left,right)
    c=s[left]; win[c]-=1
    if c in need and win[c]<need[c]: have-=1
    left+=1
  return "" if best[0]==float("inf") else s[best[1]:best[2]+1]
if __name__=="__main__": assert Solution().minWindow("ADOBECODEBANC","ABC")=="BANC"; print("017 OK")

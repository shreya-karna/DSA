"""Character Replacement | Sliding window + max frequency | O(n)."""
class Solution:
 def characterReplacement(self,s,k):
  count={}; left=mf=best=0
  for right,ch in enumerate(s):
   count[ch]=count.get(ch,0)+1; mf=max(mf,count[ch])
   while right-left+1-mf>k:
    count[s[left]]-=1; left+=1
   best=max(best,right-left+1)
  return best
if __name__=="__main__": assert Solution().characterReplacement("AABABBA",1)==4; print("016 OK")

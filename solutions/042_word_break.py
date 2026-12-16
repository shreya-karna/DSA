"""Word Break | Prefix dynamic programming | O(n^2) expected time, O(n) space."""
class Solution:
 def wordBreak(self,s,wordDict):
  words=set(wordDict); dp=[False]*(len(s)+1); dp[0]=True
  for i in range(1,len(s)+1): dp[i]=any(dp[j] and s[j:i] in words for j in range(i))
  return dp[-1]
if __name__=="__main__": assert Solution().wordBreak("leetcode",["leet","code"]); assert not Solution().wordBreak("catsandog",["cats","dog","sand","and","cat"]); print("042 OK")

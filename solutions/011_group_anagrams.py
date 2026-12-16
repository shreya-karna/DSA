"""Group Anagrams | Frequency signature | O(total characters)."""
from collections import defaultdict,Counter
class Solution:
 def groupAnagrams(self,strs):
  d=defaultdict(list)
  for s in strs: d[tuple(sorted(Counter(s).items()))].append(s)
  return list(d.values())
if __name__=="__main__": assert sorted(map(sorted,Solution().groupAnagrams(["eat","tea","tan","ate","nat","bat"])))==[["ate","eat","tea"],["bat"],["nat","tan"]]; print("011 OK")

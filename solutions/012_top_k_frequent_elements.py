"""Top K Frequent Elements | Bucket sort | O(n) time and space."""
from collections import Counter
class Solution:
 def topKFrequent(self,nums,k):
  b=[[] for _ in range(len(nums)+1)]
  for x,c in Counter(nums).items(): b[c].append(x)
  return [x for bucket in b[::-1] for x in bucket][:k]
if __name__=="__main__": assert set(Solution().topKFrequent([1,1,1,2,2,3],2))=={1,2}; print("012 OK")

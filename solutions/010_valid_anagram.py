"""Valid Anagram | Frequency map | O(n) time, O(k) space."""
from collections import Counter
class Solution:
 def isAnagram(self,s,t): return Counter(s)==Counter(t)
if __name__=="__main__": assert Solution().isAnagram("anagram","nagaram"); assert not Solution().isAnagram("rat","car"); print("010 OK")

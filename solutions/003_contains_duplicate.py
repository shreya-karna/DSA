"""Contains Duplicate | Set | O(n) time and space."""
class Solution:
 def containsDuplicate(self, nums): return len(nums)!=len(set(nums))
if __name__=="__main__": assert Solution().containsDuplicate([1,2,3,1]); assert not Solution().containsDuplicate([1,2,3]); print("003 OK")

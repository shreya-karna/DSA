"""Two Sum | Hash map | O(n) time, O(n) space."""
class Solution:
 def twoSum(self, nums, target):
  seen={}
  for i,x in enumerate(nums):
   if target-x in seen: return [seen[target-x],i]
   seen[x]=i
  return []
if __name__=="__main__": assert Solution().twoSum([2,7,11,15],9)==[0,1]; print("001 OK")

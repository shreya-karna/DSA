"""Merge Intervals | Sort + merge overlap | O(n log n) time."""
class Solution:
 def merge(self,intervals):
  if not intervals: return []
  out=[sorted(intervals)[0][:]]
  for start,end in sorted(intervals)[1:]:
   if start<=out[-1][1]: out[-1][1]=max(out[-1][1],end)
   else: out.append([start,end])
  return out
if __name__=="__main__": assert Solution().merge([[1,3],[2,6],[8,10],[15,18]])==[[1,6],[8,10],[15,18]]; print("048 OK")

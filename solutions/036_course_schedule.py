"""Course Schedule | Kahn topological sort | O(V+E) time and space."""
from collections import deque
class Solution:
 def canFinish(self,n,prerequisites):
  g=[[] for _ in range(n)]; indeg=[0]*n
  for course,pre in prerequisites: g[pre].append(course); indeg[course]+=1
  q=deque(i for i,d in enumerate(indeg) if d==0); done=0
  while q:
   u=q.popleft(); done+=1
   for v in g[u]:
    indeg[v]-=1
    if indeg[v]==0: q.append(v)
  return done==n
if __name__=="__main__": assert Solution().canFinish(2,[[1,0]]); assert not Solution().canFinish(2,[[1,0],[0,1]]); print("036 OK")

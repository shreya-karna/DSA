"""Rotting Oranges | Multi-source BFS | O(rows*cols) time and space."""
from collections import deque
class Solution:
 def orangesRotting(self,g):
  m,n=len(g),len(g[0]); q=deque(); fresh=0
  for r in range(m):
   for c in range(n):
    if g[r][c]==2: q.append((r,c,0))
    elif g[r][c]==1: fresh+=1
  minutes=0
  while q:
   r,c,t=q.popleft(); minutes=max(minutes,t)
   for a,b in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
    if 0<=a<m and 0<=b<n and g[a][b]==1:
     g[a][b]=2; fresh-=1; q.append((a,b,t+1))
  return minutes if fresh==0 else -1
if __name__=="__main__": assert Solution().orangesRotting([[2,1,1],[1,1,0],[0,1,1]])==4; print("038 OK")

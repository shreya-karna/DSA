"""Number of Islands | Flood-fill DFS | O(rows*cols) time and worst-case space."""
class Solution:
 def numIslands(self,g):
  if not g: return 0
  m,n=len(g),len(g[0]); count=0
  def dfs(r,c):
   if r<0 or c<0 or r>=m or c>=n or g[r][c]!="1": return
   g[r][c]="0"
   for dr,dc in ((1,0),(-1,0),(0,1),(0,-1)): dfs(r+dr,c+dc)
  for r in range(m):
   for c in range(n):
    if g[r][c]=="1": count+=1; dfs(r,c)
  return count
if __name__=="__main__": assert Solution().numIslands([list("11000"),list("11000"),list("00100"),list("00011")])==3; print("034 OK")

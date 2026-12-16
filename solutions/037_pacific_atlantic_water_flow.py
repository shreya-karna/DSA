"""Pacific Atlantic Water Flow | Reverse graph traversal from borders | O(m*n)."""
class Solution:
 def pacificAtlantic(self,h):
  if not h or not h[0]: return []
  m,n=len(h),len(h[0])
  def visit(starts):
   seen=set(); stack=list(starts)
   while stack:
    r,c=stack.pop()
    if (r,c) in seen: continue
    seen.add((r,c))
    for a,b in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
     if 0<=a<m and 0<=b<n and h[a][b]>=h[r][c] and (a,b) not in seen: stack.append((a,b))
   return seen
  p=visit([(r,0) for r in range(m)]+[(0,c) for c in range(n)])
  a=visit([(r,n-1) for r in range(m)]+[(m-1,c) for c in range(n)])
  return [list(x) for x in sorted(p&a)]
if __name__=="__main__":
 h=[[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]; assert len(Solution().pacificAtlantic(h))==7; print("037 OK")

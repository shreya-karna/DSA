"""Clone Graph | DFS + visited map | O(V+E) time and space."""
class Node:
 def __init__(self,val=0,neighbors=None): self.val,self.neighbors=val,neighbors or []
class Solution:
 def cloneGraph(self,node):
  copies={}
  def dfs(x):
   if x in copies: return copies[x]
   copies[x]=Node(x.val); copies[x].neighbors=[dfs(y) for y in x.neighbors]
   return copies[x]
  return dfs(node) if node else None
if __name__=="__main__":
 a,b=Node(1),Node(2); a.neighbors=[b]; b.neighbors=[a]; c=Solution().cloneGraph(a); assert c is not a and c.neighbors[0].neighbors[0] is c; print("035 OK")

"""Valid Parentheses | Stack | O(n) time and space."""
class Solution:
 def isValid(self,s):
  pairs={")":"(","]":"[","}":"{"}; st=[]
  for c in s:
   if c in "([{": st.append(c)
   elif not st or st.pop()!=pairs.get(c): return False
  return not st
if __name__=="__main__": assert Solution().isValid("()[]{}"); assert not Solution().isValid("(]"); print("018 OK")

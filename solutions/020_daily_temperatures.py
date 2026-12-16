"""Daily Temperatures | Monotonic stack | O(n) time and space."""
class Solution:
 def dailyTemperatures(self,t):
  ans=[0]*len(t); st=[]
  for i,x in enumerate(t):
   while st and t[st[-1]]<x:
    j=st.pop(); ans[j]=i-j
   st.append(i)
  return ans
if __name__=="__main__": assert Solution().dailyTemperatures([73,74,75,71,69,72,76,73])==[1,1,4,2,1,1,0,0]; print("020 OK")

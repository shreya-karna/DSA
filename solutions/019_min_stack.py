"""Min Stack | Store prefix minimum alongside each value | O(1) operations."""
class MinStack:
 def __init__(self): self.s=[]
 def push(self,val): self.s.append((val,min(val,self.s[-1][1]) if self.s else val))
 def pop(self): self.s.pop()
 def top(self): return self.s[-1][0]
 def getMin(self): return self.s[-1][1]
if __name__=="__main__":
 s=MinStack(); s.push(-2); s.push(0); s.push(-3); assert s.getMin()==-3; s.pop(); assert s.top()==0 and s.getMin()==-2; print("019 OK")

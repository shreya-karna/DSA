"""LRU Cache | OrderedDict | O(1) average get/put."""
from collections import OrderedDict
class LRUCache:
 def __init__(self,capacity):
  if capacity<0: raise ValueError("capacity must be non-negative")
  self.capacity=capacity; self.data=OrderedDict()
 def get(self,key):
  if key not in self.data: return -1
  self.data.move_to_end(key); return self.data[key]
 def put(self,key,value):
  if self.capacity==0: return
  if key in self.data: self.data.move_to_end(key)
  self.data[key]=value
  if len(self.data)>self.capacity: self.data.popitem(last=False)
if __name__=="__main__":
 c=LRUCache(2); c.put(1,1); c.put(2,2); assert c.get(1)==1; c.put(3,3); assert c.get(2)==-1; c.put(4,4); assert c.get(1)==-1 and c.get(3)==3 and c.get(4)==4; print("050 OK")

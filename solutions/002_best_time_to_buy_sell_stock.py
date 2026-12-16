"""Best Time to Buy and Sell Stock | One pass | O(n), O(1)."""
class Solution:
 def maxProfit(self, prices):
  low=float("inf"); best=0
  for p in prices: low=min(low,p); best=max(best,p-low)
  return best
if __name__=="__main__": assert Solution().maxProfit([7,1,5,3,6,4])==5; print("002 OK")

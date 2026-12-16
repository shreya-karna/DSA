"""Coin Change | Bottom-up unbounded knapsack DP | O(amount*coins), O(amount)."""
class Solution:
 def coinChange(self,coins,amount):
  dp=[amount+1]*(amount+1); dp[0]=0
  for x in range(1,amount+1):
   for c in coins:
    if c<=x: dp[x]=min(dp[x],dp[x-c]+1)
  return -1 if dp[amount]>amount else dp[amount]
if __name__=="__main__": assert Solution().coinChange([1,2,5],11)==3; assert Solution().coinChange([2],3)==-1; print("040 OK")

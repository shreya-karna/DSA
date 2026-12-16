"""Valid Palindrome | Alphanumeric two pointers | O(n), O(1)."""
class Solution:
 def isPalindrome(self,s):
  l,r=0,len(s)-1
  while l<r:
   while l<r and not s[l].isalnum(): l+=1
   while l<r and not s[r].isalnum(): r-=1
   if s[l].lower()!=s[r].lower(): return False
   l+=1; r-=1
  return True
if __name__=="__main__": assert Solution().isPalindrome("A man, a plan, a canal: Panama"); print("014 OK")

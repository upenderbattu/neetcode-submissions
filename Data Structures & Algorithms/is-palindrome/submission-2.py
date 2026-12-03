class Solution:
    def isPalindrome(self, s: str) -> bool:
       ch_lower = s.lower()
       lst = []
       for i in ch_lower:
           if i.isalnum() :
               lst.append(i)
       return lst == lst[::-1]
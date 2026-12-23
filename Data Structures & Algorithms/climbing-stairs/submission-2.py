class Solution:
    def climbStairs(self, n: int) -> int:
        one, two = 1,1 
        if n<=2:
            return n
        for _ in range(n-1):
           one, two = one + two, one
        return one
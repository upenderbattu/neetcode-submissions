class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num1 = sorted(nums)
        current = 1
        longest = 1
        if len(num1) == 0:
            return 0
        for i in range(1, len(num1)):
            if num1[i] == num1[i-1]:
                continue
            if num1[i] == num1[i-1] + 1:
                current += 1
            else:
                current = 1
            longest = max(longest, current)
        return longest
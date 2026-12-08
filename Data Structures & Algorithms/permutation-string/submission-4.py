from collections import Counter

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        if k > len(s2):
            return False

        need = Counter(s1)              # letter counts of s1
        window = Counter(s2[:k])        # counts of the first window

        if window == need:
            return True

        for right in range(k, len(s2)):
            window[s2[right]] += 1          # letter entering on the right
            left_char = s2[right - k]
            window[left_char] -= 1          # letter leaving on the left
            if window[left_char] == 0:
                del window[left_char]       # remove zeros so == works
            if window == need:
                return True
        return False
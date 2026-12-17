class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)
        res = []
        for wrd in strs:
            srtd_word = tuple(sorted(wrd))
            d[srtd_word].append(wrd)
        for value in d.values():
            res.append(value)
        return res

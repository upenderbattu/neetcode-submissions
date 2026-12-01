class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict = {}
        for wrd in strs:
            srtd_word = sorted(wrd)
            srtd_word_string = ''.join(srtd_word)

            if srtd_word_string not in dict:
                dict[srtd_word_string] = []
            dict[srtd_word_string].append(wrd)
        return list(dict.values())

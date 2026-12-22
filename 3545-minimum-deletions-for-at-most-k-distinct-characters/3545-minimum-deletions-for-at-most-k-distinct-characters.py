class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}
        for char in s:
            freq[char] = freq.get(char,0) + 1
        distinct = len(freq)
        if distinct <= k:
            return 0
        frequencies = sorted(freq.values())
        result = 0
        for i in range(distinct-k):
            result += frequencies[i]
        return result 
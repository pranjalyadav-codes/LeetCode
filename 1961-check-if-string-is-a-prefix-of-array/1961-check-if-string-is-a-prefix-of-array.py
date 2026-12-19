class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        for w in words:
            if s[i:i + len(w)] != w:
                return False
            i += len(w)
            if i == len(s):
                return True
            if i > len(s):
                return False
        return False
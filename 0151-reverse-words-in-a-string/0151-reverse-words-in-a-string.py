class Solution:
    def reverseWords(self, s: str) -> str:
        box = s.split()
        result = []
        for i in range(len(box) - 1, -1, -1):
            result.append(box[i])
        return " ".join(result)
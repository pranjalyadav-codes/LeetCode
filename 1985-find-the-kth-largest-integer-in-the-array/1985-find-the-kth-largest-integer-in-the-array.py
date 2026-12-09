class Solution:
    def kthLargestNumber(self, nums: list[str], k: int) -> str:
        num = []
        for i in nums:
            num.append(int(i))
        num.sort(reverse=True)
        return str(num[k-1])
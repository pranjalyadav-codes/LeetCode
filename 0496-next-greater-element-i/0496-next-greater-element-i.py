class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        nge = {}
        for num in nums2:
            while stack and num > stack[-1]:
                smaller = stack.pop()
                nge[smaller] = num
            stack.append(num)
        while stack:
            nge[stack.pop()] = -1
        result = []
        for num in nums1:
            result.append(nge[num])
        return result
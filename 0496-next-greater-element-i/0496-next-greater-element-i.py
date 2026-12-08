class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        stack = []
        for num in nums1:
            index = nums2.index(num)
            greater = -1

            for i in range(index+1, len(nums2)):
                if nums2[i] > num:
                    greater = nums2[i]
                    break
            stack.append(greater)
        return stack
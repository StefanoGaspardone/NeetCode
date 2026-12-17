class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complementary = {}

        for idx, num in enumerate(nums):
            if num in complementary:
                return [complementary[num], idx]

            remaining = target - num
            complementary[remaining] = idx

        return [-1, -1]
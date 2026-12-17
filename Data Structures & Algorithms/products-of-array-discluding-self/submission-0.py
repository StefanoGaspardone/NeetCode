class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0 for i in range(n)]

        zeros = 0
        prod = 1
        for num in nums:
            if num != 0:
                prod *= num
            else:
                zeros += 1

        for i in range(n):
            if zeros >= 2:
                res[i] = 0
            elif zeros == 1:
                if nums[i] == 0:
                    res[i] = prod
                else:
                    res[i] = 0
            else:
                res[i] = prod // nums[i]

        return res
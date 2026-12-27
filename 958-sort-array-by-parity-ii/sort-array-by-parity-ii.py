class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        s = 0
        n = len(nums)

        for i in range(n):
            if nums[i] % 2 == 0 and i % 2 != 0:
                while nums[s] % 2 == 0:
                    s += 2

                nums[i], nums[s] = nums[s], nums[i]

        return nums
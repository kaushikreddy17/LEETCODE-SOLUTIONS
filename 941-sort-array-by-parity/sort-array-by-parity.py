class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        s=0
        n=len(nums)
        for i in range(n):
            if nums[i]%2==0:
                temp=nums[i]
                nums[i]=nums[s]
                nums[s]=temp
                s=s+1
        return nums
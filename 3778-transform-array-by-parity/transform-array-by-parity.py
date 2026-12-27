class Solution:
    def transformArray(self, nums: List[int]) -> List[int]:
        ans=[]
        n=len(nums)
        a=1
        b=0
        for i in range(n):
            if nums[i]%2==0:
                ans.append(b)

            else:
                ans.append(a)
        ans.sort()
        
        return ans
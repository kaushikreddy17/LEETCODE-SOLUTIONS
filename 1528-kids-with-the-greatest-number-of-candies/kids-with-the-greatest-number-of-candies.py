class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        ans=[]
        for i in candies:
            ans.append(i+extraCandies>=max(candies))
        return ans
             
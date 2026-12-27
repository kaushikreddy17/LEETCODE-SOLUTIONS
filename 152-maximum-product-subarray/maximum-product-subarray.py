class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        #initialise max and min products.
        max_product = nums[0]
        min_product = nums[0]
        ans = nums[0]
        for i in range(1,len(nums)):
            if nums[i] < 0 :
                #swap the values for sign reversing
                max_product , min_product = min_product , max_product

            #decide whether you want to continue with existing product values OR if you want to start from new index. (If you encounter a 0 , this will come into practice.)

            max_product = max(max_product * nums[i], nums[i]) 
            min_product = min(min_product * nums[i] , nums[i])

            #Maintain a global variable to store result after every iteration.

            ans = max(max_product , ans) 

        return ans 












        
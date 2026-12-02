class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        pre_product = [1] * len(nums)
        post_product = [1] * len(nums)

        pre_result = 1
        for i in range(1, len(nums)):
            pre_result *= nums[i - 1]
            pre_product[i] = pre_result

        post_result = 1
        for i in range(len(nums)-2, -1, -1):
            post_result *= nums[i+1]
            post_product[i] = post_result

        results = [0] * len(nums)
        for i in range(0, len(nums)):
            results[i] = pre_product[i] * post_product[i]
    
        return results

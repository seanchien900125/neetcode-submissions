class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        for i in range(0, len(nums)):
            x = nums[i]
            ans = target - x

            for j in range(0, len(nums)):
                if i == j: continue
                
                if nums[j] == ans:
                    return [i, j]
        
        return []

        
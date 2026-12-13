class Solution:
    def search(self, nums: List[int], target: int) -> int:

        l, r = 0, len(nums) - 1

        while l <= r:

            # 2
            m = (l + r) // 2
            
            if nums[m] == target:
                return m
            elif nums[l] <= nums[m]:
                if nums[l] <= target and target < nums[m]:
                    r = m - 1
                else:
                    l = m + 1
            else:
                if nums[m] < target and target < nums[l]:
                    l = m + 1
                else:
                    r = m - 1


            # elif nums[l] < nums[m] and nums[m] < target:
            #     l = m + 1
            # elif nums[l] < nums[m] and target < nums[m] and target > nums[l]:
            #     r = m - 1
            # elif nums[l] < nums[m] and target < nums[m] and target < nums[l]:
            #     l = m + 1
            #     #r = m - 1
            # elif nums[l] > nums[m] and nums[m] < target and nums[l] > target:
            #     l = m + 1
            # else:
            # #elif nums[l] > nums[m] and nums[m] < target and nums[l] < target:
            #     #l = m + 1
            #     r = m - 1
        
        return -1


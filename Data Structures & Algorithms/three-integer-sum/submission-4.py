class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

            nums.sort()
            results = []


            for i, a in enumerate(nums):
                
                if i and nums[i] == nums[i - 1]:
                    continue

                l_idx = i + 1
                r_idx = len(nums)-1

                while l_idx < r_idx:

                    th_sum = a + nums[l_idx] + nums[r_idx]

                    if th_sum > 0:
                        r_idx -= 1
                    elif th_sum < 0:
                        l_idx += 1
                    else:
                        results.append([a, nums[l_idx], nums[r_idx]])
                        l_idx += 1
                        while nums[l_idx] == nums[l_idx - 1] and l_idx < r_idx:
                            l_idx += 1

            return results
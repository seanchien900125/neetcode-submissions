def is_greater_one(a, b):
    return (a - b) == 1

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
        
        unit_nums = set(nums)
        sorted_nums = sorted(list(unit_nums))

        max_count = 1
        count = 1
        prev_num = 0
        for idx, num in enumerate(sorted_nums):
            if idx == 0: 
                prev_num = num
                continue

            if is_greater_one(num, prev_num):
                count += 1
            else:
                count = 1

            max_count = max(max_count, count)
            prev_num = num
        return max_count



            

            
        
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        value_store_map = {}
        for num in nums:
            if num not in value_store_map:
                value_store_map[num] = 1
            else:
                value_store_map[num] += 1

        for count in value_store_map.values():
            if count > 1: 
                return True

        return False

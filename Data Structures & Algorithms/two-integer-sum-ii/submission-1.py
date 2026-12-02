class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        store_map = defaultdict(int)
        
        for i, num in enumerate(numbers):
            if (target - num) in store_map:
                return [store_map[(target - num)]+1, i+1]
            else:
                store_map[num] = i
        
        return []
            
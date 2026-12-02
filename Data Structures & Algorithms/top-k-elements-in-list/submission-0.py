class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        counts = {}
        for num in nums:
            counts[num] = 1 + counts.get(num, 0)

        
        num_count_pair = []

        for num, count in counts.items():
            num_count_pair.append([count, num])
        
        num_count_pair.sort()


        res = []
        while len(res) < k:
            res.append(num_count_pair.pop()[1])
        
        return res
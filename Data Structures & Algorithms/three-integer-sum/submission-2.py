class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        sorted_nums = sorted(nums)

        num_mp = defaultdict(int)
        for num in sorted_nums:
            num_mp[num] += 1

        results = []

        for l in range(len(sorted_nums)):
            num_l = sorted_nums[l]
            num_mp[num_l] -= 1
            if l and sorted_nums[l] == sorted_nums[l-1]:
                continue

            for r in range(l+1, len(sorted_nums)):
                num_r = sorted_nums[r]
                num_mp[num_r] -= 1
                if r - 1 > l and sorted_nums[r] == sorted_nums[r-1]:
                    continue
        
                target = -(num_l + num_r)
                if target in num_mp and num_mp[target] > 0:
                    results.append([num_l, target, num_r])

            for r in range(l+1, len(sorted_nums)):
                num_mp[sorted_nums[r]] += 1
            
        return results
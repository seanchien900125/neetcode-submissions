
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        if len(strs) == 1:
            return [strs]

        anagrams_group = defaultdict(list)

        for s_in in strs:
            sorted_str = ''.join(sorted(s_in))
            anagrams_group[sorted_str].append(s_in)

        return list(anagrams_group.values())
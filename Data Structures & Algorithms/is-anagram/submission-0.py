class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if set(s) != set(t): return False

        s_char_store_map = {}
        for char in s:
            if char not in s_char_store_map:
                s_char_store_map[char] = 1
            else:
                s_char_store_map[char] += 1
        t_char_store_map = {}
        for char in t:
            if char not in t_char_store_map:
                t_char_store_map[char] = 1
            else:
                t_char_store_map[char] += 1             
        
        for char in s:
            if char not in t_char_store_map:
                return False
            
            if t_char_store_map[char] != s_char_store_map[char]:
                return False

        return True
def is_letters(s: str):
    return ord('a') <= ord(s) <= ord('z') or \
            ord('A') <= ord(s) <= ord('Z') or \
              ord('0') <= ord(s) <= ord('9')

class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        l_idx, r_idx = 0, len(s) - 1

        while l_idx < r_idx:

            l_c = s[l_idx]
            r_c = s[r_idx]

            if not is_letters(l_c):
                l_idx += 1
                continue

            if not is_letters(r_c):
                r_idx -= 1
                continue

            if r_c.lower() != l_c.lower():
                return False
        
            r_idx -= 1
            l_idx += 1
        return True
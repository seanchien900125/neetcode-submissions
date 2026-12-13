

def compute_hour(piles, k):
    return sum(num//k + 1 if num % k != 0 else num // k for num in piles)


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        sorted_piles = sorted(piles)

        l, r = 1, sorted_piles[-1]
        res = r

        while l <= r:
            k = (l+r) // 2
            need_h = compute_hour(piles, k)

            if need_h > h:
                l = k + 1
            else:
                r = k - 1
                res = k
        return res
        
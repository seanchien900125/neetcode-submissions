class Solution:
    def maxArea(self, heights: List[int]) -> int:

        max_area = 0

        l, r = 0, len(heights) - 1

        while l < r:

            h_l = heights[l]
            h_r = heights[r]

            total_h = min(h_l, h_r)

            area = (r-l) * total_h

            max_area = max(max_area, area)

            if h_l > h_r:
                r -= 1
            else:
                l += 1

        return max_area

        
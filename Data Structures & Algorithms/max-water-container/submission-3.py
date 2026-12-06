class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights)-1
        max_water = 0
        while l < r:
            lh, rh = heights[l], heights[r]
            if lh > rh:
                water = rh * (r-l)
                r -= 1
            else:
                water = lh * (r-l)
                l += 1
            max_water = max(max_water, water)
        return max_water
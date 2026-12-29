class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        best = 0
        while l < r:
            new_cap = (r - l) * min(heights[r], heights[l])
            best = max(new_cap, best)
            if heights[l] < heights[r]:
                l += 1
            else: 
                r -= 1
        return best
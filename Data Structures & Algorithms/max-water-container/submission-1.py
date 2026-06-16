class Solution:
    def maxArea(self, heights: List[int]) -> int:
        output = 0
        j = len(heights) - 1
        i = 0
        while i < j:
            height = min(heights[i], heights[j])
            area = (j - i) * height
            output = max(area, output)

            if height == heights[i]:
                i += 1
            else:
                j -= 1
        
        return output
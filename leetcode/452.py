#Minimum Number of Arrows to Burst Balloons
class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key=lambda x: x[1])
        arrows = 1
        position = points[0][1]
        for start,end in points:
            if start>position:
                arrows += 1
                position = end
        return arrows
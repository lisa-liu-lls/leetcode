class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x: x[1])
        count = 0
        rightmost = intervals[0][1]
        for i in range(1, len(intervals)):
            if rightmost > intervals[i][0]:
                count += 1
            else:
                rightmost = intervals[i][1]
        return count

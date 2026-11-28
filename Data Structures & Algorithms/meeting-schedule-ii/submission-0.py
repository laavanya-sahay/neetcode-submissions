"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

# [(8, 12), (10, 15), (10, 20), (15, 20)]
# 3 rooms

# [(8, 1), (12, -1), (10, 1), (15, -1), (10, 1) (20, -1), (15, 1) (20, -1)]
# [(8, 1), (12, -1), (10, 1), (15, -1), (10, 1) (20, -1), (15, 1) (20, -1)]
# [(8, 1), (10, 1), (10, 1), (12, -1), (15, -1), (15, 1), (20, -1), (20, -1)]

# [(10, 11), (10, 12), (10, 14)]
# [(10, 1), (10, 1), (10, 1), ...]

# [(0, 8), (8, 10)]
# [(0, 1), (8, -1), (8, 1), (10, -1)]


class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        times = []
        for interval in intervals:
            start = (interval.start, 1)
            end = (interval.end, -1)
            times.append(start)
            times.append(end)

        times.sort()

        count = 0
        result = 0

        for time in times:
            count += time[1] 
            result = max(result, count)

        return result

"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        starts = [intv.start for intv in intervals]
        ends = [intv.end for intv in intervals]
        starts.sort()
        ends.sort()
        n = len(intervals)
        res = 0
        
        i = 0
        j = 0
        cnt = 0
        while i < n and j < n:
            if starts[i] < ends[j]:
                cnt += 1
                i += 1
            else:
                cnt -= 1
                j += 1
            res = max(res, cnt)
        return res

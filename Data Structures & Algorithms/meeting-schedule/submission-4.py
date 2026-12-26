"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if len(intervals) == 0:
            return True
        intervals.sort(key=lambda item:item.end)
        ed = intervals[0].end

        for i in range(1, len(intervals)):
            intv = intervals[i]
            if ed > intv.start:
                return False
            else:
                ed = intv.end

        return True
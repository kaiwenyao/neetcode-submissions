class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda item: item[1])
        cnt = 1
        ed = intervals[0][1]

        for i in range(1, len(intervals)):
            intv = intervals[i]

            if ed <= intv[0]:
                cnt += 1
                ed = intv[1]

        return len(intervals) - cnt

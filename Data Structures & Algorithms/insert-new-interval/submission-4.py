class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals.append(newInterval)
        intervals.sort(key=lambda item:item[0])

        res = []
        res.append(intervals[0])

        for i in range(1, len(intervals)):
            intv = intervals[i]
            
            last = res[-1]
            if last[1] >= intv[0]:
                last[1] = max(last[1], intv[1])
            else:
                res.append(intv)
        return res

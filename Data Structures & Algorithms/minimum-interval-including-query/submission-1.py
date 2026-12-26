class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        
        intervals.sort(key=lambda item:item[0])
        

        sorted_q = sorted((q, i) for i, q in enumerate(queries))

        res = [-1] * len(sorted_q)


        st = 0
        pq = [] 
        for i in range(len(sorted_q)):
            query = sorted_q[i][0]
            for j in range(st, len(intervals)):
                intv = intervals[j]
                # if intv[0] <= query <= intv[1]:
                #     heapq.heappush(pq, intv[1] - intv[0] + 1)
                # elif query > intv[1]:
                #     st += 1
                if intv[0] > query:
                    break
                heapq.heappush(pq, (intv[1] - intv[0] + 1, intv[1]))
                st += 1
            while pq and pq[0][1] < query:
                heapq.heappop(pq)
            res[i] = -1 if len(pq) == 0 else pq[0][0]
        
            

        
        ans = [-1] * len(sorted_q)
        for i in range(len(res)):
            ans[sorted_q[i][1]] = res[i]
                

        return ans
        
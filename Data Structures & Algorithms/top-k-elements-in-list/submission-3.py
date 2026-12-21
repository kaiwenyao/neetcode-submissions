class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)
        d = sorted(c.items(), key=lambda item:item[1], reverse=True)
        res = []
        for i in range(k):
            res.append(d[i][0])
        return res

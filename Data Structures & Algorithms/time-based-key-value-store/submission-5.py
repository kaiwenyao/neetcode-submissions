class TimeMap:

    def __init__(self):
        self.m = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.m[key].append([value, timestamp])
        

    def get(self, key: str, timestamp: int) -> str:
        lst = self.m[key]
        if len(lst) == 0:
            return ""
        l = 0
        r = len(lst) - 1
        while l < r:
            mid = l + r + 1 >> 1
            if lst[mid][1] <= timestamp:
                l = mid
            else:
                r = mid - 1

        return lst[l][0] if lst[l][1] <= timestamp else ""
        

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l1 = len(s1)
        l2 = len(s2)
        if l1 > l2:
            return False
        
        c1 = Counter(s1)

        # c2 = defaultdict(int)
        c2 = Counter()
        l = 0
        r = 0
        while r < l2:
            c = s2[r]
            r += 1
            # print(f"new is {c}")
            
            c2[c] += 1
            while r - l > l1:
                d = s2[l]
                c2[d] -= 1
                l += 1
            if c1 == c2:
                return True
        return False
            
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        ct = Counter(t)
        cnt = defaultdict(int)
        
        total = len(ct)

        cur = 0
        res = len(s) + 1
        st = 0
        l = 0
        r = 0
        while r < len(s):
            c = s[r]
            r += 1
            cnt[c] += 1
            if cnt[c] == ct[c]:
                cur += 1
            
            while l < r and cur == total:
                if r - l < res:
                    res = r - l
                    st = l

                d = s[l]
                if cnt[d] == ct[d]:
                    cur -= 1
                
                cnt[d] -= 1
                l += 1
    
        return s[st:st + res] if res != len(s) + 1 else ""


            
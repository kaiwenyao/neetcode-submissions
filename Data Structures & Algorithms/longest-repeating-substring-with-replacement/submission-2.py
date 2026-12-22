class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        r = 0
        res = 0
        cnt = defaultdict(int)
        while r < len(s):
            c = s[r]
            r += 1
            cnt[c] += 1

            while sum(cnt.values()) - max(cnt.values()) > k:
                d = s[l]
                cnt[d] -= 1
                l += 1
            
            res = max(res, r - l)
        return res
            


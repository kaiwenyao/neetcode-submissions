class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        cnt = [0] * 26
        l = 0
        maxf = 0
        for r, c in enumerate(s):
            cnt[ord(c) - 65] += 1
            maxf = max(maxf, cnt[ord(c) - 65])
            if (r - l + 1) - maxf > k:   # 用 if 就够了，不需要 while
                cnt[ord(s[l]) - 65] -= 1
                l += 1
        return len(s) - l

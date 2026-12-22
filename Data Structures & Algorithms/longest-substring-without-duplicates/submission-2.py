class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        st = set()

        l = 0
        r = 0

        res = 0

        while r < len(s):

            c = s[r]
            r += 1
            
            while c in st:
                d = s[l]
                st.remove(d)
                l += 1

            st.add(c)
            res = max(res, r - l)
        
        return res
                
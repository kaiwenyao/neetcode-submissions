class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res = res + str(len(s)) + "#" + s
        return res
            
    def decode(self, s: str) -> List[str]:
        res = []
        while len(s) != 0:
            i = s.find('#')
            l = int(s[:i])
            res.append(s[i + 1:i + 1 + l])
            s = s[i + 1 + l:]
        return res





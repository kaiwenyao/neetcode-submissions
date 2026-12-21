class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)
        for s in strs:
            c = Counter(s)

            d[str(sorted(c.items()))].append(s)

        return list(d.values())
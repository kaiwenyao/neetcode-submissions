class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        if len(beginWord) != len(endWord):
            return 0
        if endWord not in wordList:
            return 0
        def isValid(s1, s2):
            cnt = 0
            for i in range(0, len(s1)):
                if s1[i] != s2[i]:
                    cnt += 1
                if cnt > 1:
                    return False
            return cnt == 1 # only 1 is allowed
                

        q = deque()
        step = 0
        q.append(beginWord)

        st = set()
        st.add(beginWord)
        while q:
            step += 1
            q_len = len(q)
            for _ in range(q_len):
                cur = q.popleft()
                if cur == endWord:
                    return step
                for nxt in wordList:
                    if isValid(nxt, cur) and nxt not in st:
                        
                        q.append(nxt)
                        st.add(nxt)
                        
        return 0





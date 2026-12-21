class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = [set() for _ in range(9)]
        col = [set() for _ in range(9)]
        box = [set() for _ in range(9)]


        for i in range(9):
            for j in range(9):
                v = board[i][j]
                if v == ".":
                    continue
                b = (i // 3) * 3 + (j // 3)
                if v in row[i] or v in col[j] or v in box[b]:
                    return False
                row[i].add(v)
                col[j].add(v)
                box[b].add(v)
        return True
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        col = defaultdict(set)
        rows = defaultdict(set)
        boxes = defaultdict(set)

        for c in range(9):
            for r in range(9):
                val = board[c][r]
                if val == ".":
                    continue
                key = (c // 3, r //3)
                if val in col[c] or val in rows[r] or val in boxes[key]:
                    return False
                col[c].add(val)
                rows[r].add(val)
                boxes[key].add(val)
        return True
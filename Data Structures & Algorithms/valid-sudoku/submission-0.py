class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen=set()

        for r in range(9):
            for c in range(9):
                val=board[r][c]
                if val == ".":
                    continue
                markers=[
                    ("row",r,val),
                    ("col",c,val),
                    ("box",r//3,c//3,val)
                ]

                for m in markers:
                    if m in seen:
                        return False
                    seen.add(m)
        return True

        
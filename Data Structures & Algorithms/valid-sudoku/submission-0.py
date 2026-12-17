class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # rows
        for i in range(9):
            seen = set()

            for num in board[i]:
                if num != "." and num in seen:
                    return False
                else:
                    seen.add(num)

        # cols
        for i in range(9):
            seen = set()

            for j in range(9):
                if board[j][i] != "." and board[j][i] in seen:
                    return False
                else:
                    seen.add(board[j][i])

        # boxes
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                seen = set()

                for r in range(i, i + 3):
                    for c in range(j, j + 3):
                        if board[r][c] != "." and board[r][c] in seen:
                            return False
                        else:
                            seen.add(board[r][c])

        return True
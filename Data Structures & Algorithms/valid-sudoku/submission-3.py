class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        for i in range(9):
            rows = set()
            cols = set()
            for j in range(9):
                if board[i][j] != ".":
                    if board[i][j] in rows:
                        return False 
                    rows.add(board[i][j])

                if board[j][i] != ".":
                    if board[j][i] in cols:
                        return False 
                    cols.add(board[j][i])


        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                nums = set()
                
                for i in range(box_row, box_row + 3):
                    for j in range(box_col, box_col + 3):
                        if board[i][j] != ".":
                            if board[i][j] in nums:
                                return False 
                            nums.add(board[i][j])
    
        return True

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        rows = set()
        cols = set()
        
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
                
        print(cols)
        print(rows)

        outer_low = 0 
        outer_high = 3

        while outer_low <= 9 and outer_high <= 9:
            inner_low = 0 
            inner_high = 3
            while inner_low <= 9 and inner_high <= 9:
                
                nums = set()
                for i in range(outer_low, outer_high):
                    for j in range(inner_low, inner_high):
                        if board[i][j] == ".":
                            continue
                        if board[i][j] in nums:
                            return False 
                        nums.add(board[i][j])
                inner_low +=3 
                inner_high +=3
            
            outer_low+=3
            outer_high +=3
    
        return True

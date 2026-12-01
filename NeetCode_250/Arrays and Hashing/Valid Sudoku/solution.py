class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # board is a list of lists
        # each list is a row
        # indicies are columns
        # no row contains dupes --> no dupes in each list
        # no col contains dupes --> no dupes in all lists at column i
        # no sub-box contains dupes

        for row in board:
            nums = []
            for num in row:
                if num in nums:
                    return False
                elif num != ".":
                    nums.append(num)

        
        for col in range(9):
            unique_nums = []
            for row in range(9):
                if board[row][col] in unique_nums:
                    return False
                elif board[row][col] != ".":
                    unique_nums.append(board[row][col])

        # starting coords of each sub-box
        # 00, 03, 06
        # 30, 33, 36
        # 60, 63, 66

        for start_row in range(0, 9, 3):
            for start_col in range(0, 9, 3):
                unique_nums = set()
                for row in range(start_row, start_row + 3):
                    for col in range(start_col, start_col + 3):
                        if board[row][col] == ".":
                            continue
                        if board[row][col] in unique_nums:
                            return False
                        unique_nums.add(board[row][col])
        
        return True
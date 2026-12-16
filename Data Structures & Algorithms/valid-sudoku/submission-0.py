class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            temp = []
            for digit in row:
                if digit in temp:
                    return False
                if digit == ".":
                    continue
                else:
                    temp.append(digit)

        rows = len(board)
        cols = len(board[0])

        for col in range(cols):
            temp = []
            for row in range(rows):
                if board[row][col] in temp:
                    return False
                if board[row][col] == ".":
                    continue
                else:
                    temp.append(board[row][col])

        for i in range(0, 7, 3):
            for j in range(0, 7, 3):
                temp = []
                for k in range(3):
                    for l in range(3):
                        if board[i + k][j + l] in temp:
                            return False
                        if board[i + k][j + l] == ".":
                            continue
                        else:
                            temp.append(board[i + k][j + l])
                print(" ")
            print(" ")
                

        return True
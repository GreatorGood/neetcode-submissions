class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows = len(board)
        cols = len(board[0])
        def dfs(i,j):
            if i < 0 or i> rows-1:
                return
            if j<0 or j>cols-1:
                return
            
            if board[i][j] == 'X' or board[i][j] == '-1':
                return
            
            board[i][j] = '-1'

            dfs(i+1,j)
            dfs(i,j+1)
            dfs(i-1,j)
            dfs(i,j-1)
        
        for i in range(cols):
            dfs(0,i)

        for i in range(1,rows):
            dfs(i,cols-1)

        for i in range(cols-2,-1,-1):
            dfs(rows-1,i)

        for i in range(rows-2,0,-1):
            dfs(i,0)
        
        for i in range(rows):
            for j in range(cols):

                if board[i][j] == '-1':
                    board[i][j] = 'O'
                elif board[i][j] =='O':
                    board[i][j] = 'X'


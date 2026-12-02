class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m = len(board)
        n = len(board[0])

        def dfs(i, j, index):
            # Wrong character
            if board[i][j] != word[index]:
                return False

            # Found the entire word
            if index == len(word) - 1:
                return True

            # Mark current cell as visited
            temp = board[i][j]
            board[i][j] = '#'

            # Explore neighbors
            for i_off, j_off in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                r = i + i_off
                c = j + j_off

                if 0 <= r < m and 0 <= c < n:
                    if dfs(r, c, index + 1):
                        return True

            # Backtrack
            board[i][j] = temp

            return False

        # Try every cell as a starting point
        for i in range(m):
            for j in range(n):
                if board[i][j] == word[0]:
                    if dfs(i, j, 0):
                        return True

        return False
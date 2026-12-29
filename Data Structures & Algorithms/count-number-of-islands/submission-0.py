class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        self.marked = set()
        self.grid = grid
        self.height = len(grid)
        self.width = len(grid[0])

        res = 0

        for h in range(self.height):
            for w in range(self.width):
                if (w, h) not in self.marked and self.grid[h][w] == "1":
                    res += 1
                    self.spread(w, h)

        return res

    def spread(self, x, y):
        if (y >= self.height 
            or x >= self.width
            or y < 0
            or x < 0
            or self.grid[y][x] != "1"
            or (x, y) in self.marked):
            return
        
        self.marked.add((x, y))
        self.spread(x-1, y)
        self.spread(x+1, y)
        self.spread(x, y-1)
        self.spread(x, y+1)        
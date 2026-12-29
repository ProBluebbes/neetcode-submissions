class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        self.marked = set()
        self.grid = grid
        self.height = len(grid)
        self.width = len(grid[0])

        largest = 0

        for h in range(self.height):
            for w in range(self.width):
                largest = max(largest, self.spread(w, h))

        return largest

    def spread(self, x, y):
        if (y >= self.height 
            or x >= self.width
            or y < 0
            or x < 0
            or self.grid[y][x] != 1
            or (x, y) in self.marked):
            return 0
        
        self.marked.add((x, y))
        total = 1
        total += self.spread(x-1, y)
        total += self.spread(x+1, y)
        total += self.spread(x, y-1)
        total += self.spread(x, y+1)
        return total
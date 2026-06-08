from enum import Enum, auto
from termcolor import cprint


INF = 1_000_000_000


class Mode(Enum):
    BANDIT = auto()
    GOLD = auto()
    BLOCK = auto()


class Cell:
    
    def __init__(self, x, y, mode: Mode, coins: int, grid) -> None:
        self.x = x
        self.y = y
        self.mode = mode
        self.coins = coins
        self.grid = grid
        
        self.prevCell = (-INF, None, None)
        self.prevCell_gr = (-INF, None, None)
        
        
    def adj(self) -> list:
        res = []
        dx = [1, 0]
        dy = [0, 1]
        for dxx, dyy in zip(dx, dy):
            if self.grid.isVal(dxx + self.x, dyy + self.y):
                res.append(self.grid.rows[dxx + self.x][dyy + self.y])
        return res
    
    
    def r_adj(self) -> list:
        res = []
        dx = [-1, 0]
        dy = [0, -1]
        for dxx, dyy in zip(dx, dy):
            if self.grid.isVal(dxx + self.x, dyy + self.y):
                res.append(self.grid.rows[dxx + self.x][dyy + self.y])
        return res
    
    
    @property
    def coords(self) -> tuple:
        return self.x, self.y
    
    
    def __repr__(self) -> str:
        return f"{self.x, self.y}"
    
    
    def __str__(self) -> str:
        return self.__repr__()
    
    
    @property
    def symbol(self) -> str:
        if self.mode is Mode.GOLD:
            return str(self.coins)
        if self.mode is Mode.BLOCK:
            return "X"
        return "!"
    
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, self.__class__):
            raise RuntimeError
        return self.x == other.x and self.y == other.y
    
    
    def __lt__(self, other: object) -> bool:
        if not isinstance(other, self.__class__):
            raise RuntimeError
        if self.x == other.x:
            return self.y < other.y
        return self.x < other.x 


class Grid:
    
    
    def __init__(self) -> None:
        
        self.c_rows = 0
        self.c_cols = 0
        
        self.rows = []
        
        while True:
            row = input()
            if row == "":
                break
            row = row.split(" ")
            if not self.c_cols:
                self.c_cols = len(row)
                
            cells = []
            for i, cell in enumerate(row):
                if cell.isdigit():
                    coins = int(cell)
                    mode = Mode.GOLD
                elif cell == 'X':
                    coins = -INF
                    mode = Mode.BLOCK
                else:
                    coins = 0
                    mode = Mode.BANDIT
                
                cells.append(Cell(self.c_rows, i, mode, coins, self))
                
            self.c_rows += 1
            self.rows.append(cells)
                
    def isVal(self, x, y) -> bool:
        if not (x >= 0 and y >= 0 and self.c_rows > x and self.c_cols > y):
            return False
        return self.rows[x][y].mode is not Mode.BLOCK
    
    
    @property
    def start(self):
        return self.rows[0][0]
    
    
    @property
    def end(self):
        return self.rows[self.c_rows - 1][self.c_cols - 1]
    
    
    def printGrid(self, greedy_set, dp_set):
        
        for row in self.rows:
            for cell in row:
                
                color = None
                
                if cell.coords in dp_set:
                    color = "blue"
                elif cell.coords in greedy_set:
                    color = "red"
                if cell.coords in dp_set and cell.coords in greedy_set:
                    color = "magenta"
                
                cprint(cell.symbol, color, end=" ")
            print()
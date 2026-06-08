from grid import Mode, INF


class Alex:
    
    def __init__(self, grid) -> None:
        start = grid.start
        
        self.grid = grid
        self.coins = start.coins
        self.loc = start
        self.end = grid.end
        self.gettingRobbed = start.mode is Mode.BANDIT
        
        self.noSolutionGreedy = None
        self.noSolutionDP = None
        
        self.greedyPath = [(self.loc, self.coins)]
        self.dpPath = [(self.loc, self.coins)]
        
        self.dp_set = set()
        self.greedy_set = set()
        
        
    def movesGreedy(self) -> list:
        res = []
        
        if self.gettingRobbed:
            for next_cell in self.loc.adj():
                if next_cell.mode is Mode.BANDIT:
                    res.append((self.coins, True, next_cell, False))
                else:
                    res.append((max(self.coins - next_cell.coins, 0), True, next_cell, False))
        
        else:
            for next_cell in self.loc.adj():
                res.append((self.coins + next_cell.coins,
                            not (next_cell.mode is Mode.BANDIT),
                            next_cell,
                            next_cell.mode is Mode.BANDIT))
        
        res.sort()
        res.reverse()
        
        return res
        
    
    def moveGreedy(self) -> None:
        
        if self.loc == self.end:
            self.noSolutionGreedy = False
            return
        
        coins = self.coins
        cell = self.loc
        gettingRobbed = self.gettingRobbed
        moves = self.movesGreedy()
        
        for next_coins, _, next_cell, next_gettingRobbed in moves:
            
            self.gettingRobbed = next_gettingRobbed   
            self.coins = next_coins
            
            assert(coins >= 0)
                
            self.loc = next_cell
                
            self.greedyPath.append((self.loc, self.coins))
            
            self.moveGreedy()
            
            if self.noSolutionGreedy is not None:
                return
                
            self.greedyPath.pop()
            self.loc = cell
            self.coins = coins
            self.gettingRobbed = gettingRobbed
         
            
    def printGreedy(self) -> None:
        if self.loc.mode is Mode.BLOCK:
            self.noSolutionGreedy = True
        if self.noSolutionGreedy is None:
            self.moveGreedy()
            if self.noSolutionGreedy is None:
                self.noSolutionGreedy = True
                
        if self.noSolutionGreedy:
            print(f"There is no route.")
            return
        
        print(f"Route: ")
        for cell in self.greedyPath:
            print(f"\t{cell}")
        print(f"Total coins: {self.coins}")
        
        self.greedy_set = {cell[0].coords for cell in self.greedyPath}
        

    def calDP(self) -> None:
        
        for row in self.grid.rows:
            for cell in row:
                
                if cell.mode is Mode.BLOCK:
                    continue
                
                if cell is self.grid.start:
                    if cell.mode is Mode.BANDIT:
                        cell.prevCell_gr = (0, None, None)
                    else:
                        cell.prevCell = (cell.coins, None, None)
                    continue
                
                for prev_cell in cell.r_adj():
                
                    if cell.mode is Mode.GOLD:
                        
                        if prev_cell.prevCell[0] != -INF and \
                            cell.prevCell[0] < prev_cell.prevCell[0] + cell.coins:
                                cell.prevCell = (prev_cell.prevCell[0] + cell.coins,
                                                prev_cell,
                                                False)
                        if prev_cell.prevCell_gr[0] != -INF and \
                            cell.prevCell[0] < prev_cell.prevCell_gr[0] - cell.coins:
                                cell.prevCell = (prev_cell.prevCell_gr[0] - cell.coins,
                                                prev_cell,
                                                True)
                        continue
                    
                    else:
                        
                        if prev_cell.prevCell[0] != -INF and \
                            cell.prevCell_gr[0] < prev_cell.prevCell[0]:
                                cell.prevCell_gr = (prev_cell.prevCell[0],
                                                    prev_cell,
                                                    False)
                        
                        if prev_cell.prevCell_gr[0] != -INF and \
                            cell.prevCell[0] < prev_cell.prevCell_gr[0]:
                                cell.prevCell = (prev_cell.prevCell_gr[0],
                                                 prev_cell,
                                                 True)
                
    
    
    def printDP(self) -> None:
        
        if self.noSolutionDP is None:
            self.calDP()
            
        if self.grid.end.prevCell[0] == -INF and self.grid.end.prevCell_gr[0] == -INF:
            self.noSolutionDP = True
        else:
            self.noSolutionDP = False
        
        if self.noSolutionDP:
            print(f"There is no route.")
            return
        
        print(f"Route: ")

        path = []
        cell = self.grid.end, max(self.grid.end.prevCell, self.grid.end.prevCell_gr)
        total = cell[1][0]
        
        while cell[0] is not None:
            
            path.append((cell[0], cell[1][0]))
            
            if cell[1][1] is None:
                break
            
            cell = cell[1][1], cell[1][1].prevCell_gr if cell[1][2] else cell[1][1].prevCell
        
        path.reverse()
        
        for cell in path:
            print(f"\t {cell}")
            
        print(f"Total coins: {total}")
        
        self.dp_set = {cell[0].coords for cell in path}
        
            
    def printAll(self) -> None:
        self.printGreedy()
        self.printDP()
        
        self.grid.printGrid(self.greedy_set, self.dp_set)
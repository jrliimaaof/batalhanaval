import random

class Board:
    def __init__(self, name="Board"):
        self.name = name
        self.size = 10
        # grid: '.' = empty, 'S' = ship, 'X' = hit, 'o' = miss
        self.grid = [['.' for _ in range(self.size)] for _ in range(self.size)]
        self.ships = {}  # ship_name -> list of coords
        self.ship_health = {}  # ship_name -> remaining cells

    def can_place(self, r, c, length, horizontal):
        if horizontal:
            if c + length > self.size: return False
            for i in range(length):
                if self.grid[r][c+i] != '.': return False
        else:
            if r + length > self.size: return False
            for i in range(length):
                if self.grid[r+i][c] != '.': return False
        return True

    def place_ship(self, name, length, r, c, horizontal):
        coords = []
        if horizontal:
            for i in range(length):
                self.grid[r][c+i] = 'S'
                coords.append((r, c+i))
        else:
            for i in range(length):
                self.grid[r+i][c] = 'S'
                coords.append((r+i, c))
        self.ships[name] = coords
        self.ship_health[name] = length

    def auto_place_ships(self, ships):
        names = list(ships.items())
        for name, length in names:
            placed = False
            attempts = 0
            while not placed and attempts < 200:
                horizontal = random.choice([True, False])
                r = random.randrange(0, self.size)
                c = random.randrange(0, self.size)
                if self.can_place(r,c,length,horizontal):
                    self.place_ship(name, length, r, c, horizontal)
                    placed = True
                attempts += 1
            if not placed:
                raise RuntimeError(f"Não foi possível posicionar o navio {name}")

    def receive_shot(self, r, c):
        cur = self.grid[r][c]
        if cur == '.' :
            self.grid[r][c] = 'o'
            return ("miss", None)
        elif cur == 'o' or cur == 'X':
            return ("repeat", None)
        elif cur == 'S':
            self.grid[r][c] = 'X'
            # find which ship
            for name, coords in self.ships.items():
                if (r,c) in coords:
                    self.ship_health[name] -= 1
                    if self.ship_health[name] == 0:
                        return ("sunk", name)
                    else:
                        return ("hit", name)
        else:
            return ("miss", None)

    def all_sunk(self):
        return all(h == 0 for h in self.ship_health.values())

    def print_public(self, show_ships=False):
        # Header
        header = "   " + " ".join(f"{i+1:2}" for i in range(self.size))
        print(header)
        for r in range(self.size):
            row_chars = []
            for c in range(self.size):
                val = self.grid[r][c]
                disp = '.'
                if val == '.':
                    disp = '.'
                elif val == 'o':
                    disp = 'o'
                elif val == 'X':
                    disp = 'X'
                elif val == 'S':
                    disp = 'S' if show_ships else '.'
                row_chars.append(f"{disp:2}")
            print(f"{chr(ord('A')+r)}  " + " ".join(row_chars))

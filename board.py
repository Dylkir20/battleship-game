import random

from constants import BOARD_SIZE, SHIP_SIZES


class Board:
    """
    This class represents a single player's board.
    It stores where the ships are and where shots have been taken.
    """

    def __init__(self):
        # grid[r][c] will hold one character:
        # '.' = empty water
        # 'S' = ship
        # 'H' = hit
        # 'M' = miss
        self.grid = []

        # Create a BOARD_SIZE x BOARD_SIZE grid filled with '.'
        row_index = 0
        while row_index < BOARD_SIZE:
            row = []
            col_index = 0
            while col_index < BOARD_SIZE:
                row.append('.')
                col_index = col_index + 1
            self.grid.append(row)
            row_index = row_index + 1

        # Place ships randomly on this board
        self.place_all_ships()

    def place_all_ships(self):
        """
        Place all ships defined in SHIP_SIZES on the board randomly.
        """
        index = 0
        while index < len(SHIP_SIZES):
            length = SHIP_SIZES[index]
            self.place_one_ship(length)
            index = index + 1

    def place_one_ship(self, length):
        """
        Try random positions until the ship fits without overlapping.
        """
        placed = False
        while not placed:
            # Randomly choose orientation: horizontal ('H') or vertical ('V')
            orientation = random.choice(['H', 'V'])

            # Random starting cell
            start_row = random.randint(0, BOARD_SIZE - 1)
            start_col = random.randint(0, BOARD_SIZE - 1)

            if self.can_place_ship(start_row, start_col, length, orientation):
                self.really_place_ship(start_row, start_col, length, orientation)
                placed = True

    def can_place_ship(self, row, col, length, orientation):
        """
        Check if a ship of given length and orientation can be placed
        starting at (row, col) without going off the board or overlapping.
        """
        if orientation == 'H':
            # Check right boundary
            if col + length > BOARD_SIZE:
                return False

            # Check overlap
            i = 0
            while i < length:
                if self.grid[row][col + i] != '.':
                    return False
                i = i + 1

        else:  # orientation == 'V'
            # Check bottom boundary
            if row + length > BOARD_SIZE:
                return False

            # Check overlap
            i = 0
            while i < length:
                if self.grid[row + i][col] != '.':
                    return False
                i = i + 1

        # If we get here, the ship fits and doesn't overlap
        return True

    def really_place_ship(self, row, col, length, orientation):
        """
        Actually write 'S' into the grid cells for this ship.
        Assumes can_place_ship is True.
        """
        if orientation == 'H':
            i = 0
            while i < length:
                self.grid[row][col + i] = 'S'
                i = i + 1
        else:  # 'V'
            i = 0
            while i < length:
                self.grid[row + i][col] = 'S'
                i = i + 1

    def apply_shot(self, row, col):
        """
        Apply a shot to this board at (row, col).

        Returns:
            "hit"    if a ship was hit
            "miss"   if water was hit
            "repeat" if this cell was already shot before
        """
        cell = self.grid[row][col]

        if cell == 'H' or cell == 'M':
            return "repeat"
        elif cell == 'S':
            self.grid[row][col] = 'H'
            return "hit"
        elif cell == '.':
            self.grid[row][col] = 'M'
            return "miss"
        else:
            return "miss"

    def all_ships_sunk(self):
        """
        Return True if there are no 'S' cells left on the board.
        """
        row_index = 0
        while row_index < BOARD_SIZE:
            row = self.grid[row_index]
            col_index = 0
            while col_index < BOARD_SIZE:
                if row[col_index] == 'S':
                    return False
                col_index = col_index + 1
            row_index = row_index + 1
        return True

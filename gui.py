import tkinter as tk

from board import Board
from constants import BOARD_SIZE


class BattleshipGUI:
    """
    This class controls the GUI and the game logic for 2 players.
    """

    def __init__(self, root):
        # 'root' is the main Tk window that Tkinter creates.
        self.root = root
        self.root.title("Simple 2-Player Battleship (Hidden Boards)")

        # Create one Board object for each player
        self.board1 = Board()   # Player 1's ships
        self.board2 = Board()   # Player 2's ships

        # These will store the Button widgets for each player's grid
        self.p1_buttons = []
        self.p2_buttons = []

        # 1 or 2, for whose turn it is now
        self.current_player = 1

        # Flag to indicate if the game is finished
        self.game_over = False

        # A label at the top to show messages
        self.status_label = tk.Label(self.root, text="")
        self.status_label.pack(pady=5)

        # A frame to hold both boards side by side
        boards_frame = tk.Frame(self.root)
        boards_frame.pack(padx=10, pady=10)

        # Build the GUI boards (creates Buttons and puts them in grids)
        self.build_boards(boards_frame)

        # Set initial turn message and hide/show boards correctly
        self.update_status_text()
        self.update_hidden_boards()

        # A small legend at the bottom
        legend_text = "Legend: H = Hit, M = Miss\n" + \
                      "On your turn, you see only your ships.\n" + \
                      "Click the OTHER player's board to shoot."
        legend_label = tk.Label(self.root, text=legend_text)
        legend_label.pack(pady=5)

    def build_boards(self, parent):
        """
        Create the two boards of buttons: Player 1 on the left, Player 2 on the right.
        """

        # --- Player 1 board (left) ---
        p1_frame = tk.LabelFrame(parent, text="Player 1 Board")
        p1_frame.grid(row=0, column=0, padx=10)

        row_index = 0
        while row_index < BOARD_SIZE:
            row_buttons = []
            col_index = 0
            while col_index < BOARD_SIZE:
                # When this button is clicked, call handle_click with board_id=1
                btn = tk.Button(
                    p1_frame,
                    width=2,
                    height=1,
                    command=lambda r=row_index, c=col_index: self.handle_click(1, r, c)
                )

                # Initially show Player 1's ships as 'S'
                if self.board1.grid[row_index][col_index] == 'S':
                    btn.config(text='S')

                btn.grid(row=row_index, column=col_index)
                row_buttons.append(btn)
                col_index = col_index + 1

            self.p1_buttons.append(row_buttons)
            row_index = row_index + 1

        # --- Player 2 board (right) ---
        p2_frame = tk.LabelFrame(parent, text="Player 2 Board")
        p2_frame.grid(row=0, column=1, padx=10)

        row_index = 0
        while row_index < BOARD_SIZE:
            row_buttons = []
            col_index = 0
            while col_index < BOARD_SIZE:
                btn = tk.Button(
                    p2_frame,
                    width=2,
                    height=1,
                    command=lambda r=row_index, c=col_index: self.handle_click(2, r, c)
                )

                # Initially show Player 2's ships as 'S'
                if self.board2.grid[row_index][col_index] == 'S':
                    btn.config(text='S')

                btn.grid(row=row_index, column=col_index)
                row_buttons.append(btn)
                col_index = col_index + 1

            self.p2_buttons.append(row_buttons)
            row_index = row_index + 1

    def update_status_text(self):
        """
        Update the status label to show whose turn it is.
        """
        if not self.game_over:
            self.status_label.config(
                text="Player " + str(self.current_player) + "'s turn (opponent ships hidden)"
            )

    def hide_board_ships(self, board, buttons):
        """
        Hide ships ('S') on the given board, but still show hits and misses.
        """
        row = 0
        while row < BOARD_SIZE:
            col = 0
            while col < BOARD_SIZE:
                cell = board.grid[row][col]
                if cell == 'S':
                    buttons[row][col].config(text='', bg='SystemButtonFace')
                elif cell == 'H':
                    buttons[row][col].config(text='H', bg='red')
                elif cell == 'M':
                    buttons[row][col].config(text='M', bg='lightblue')
                else:  # '.'
                    buttons[row][col].config(text='', bg='SystemButtonFace')
                col = col + 1
            row = row + 1

    def show_board_ships(self, board, buttons):
        """
        Show ships and shots for the given board.
        """
        row = 0
        while row < BOARD_SIZE:
            col = 0
            while col < BOARD_SIZE:
                cell = board.grid[row][col]
                if cell == 'S':
                    buttons[row][col].config(text='S', bg='SystemButtonFace')
                elif cell == 'H':
                    buttons[row][col].config(text='H', bg='red')
                elif cell == 'M':
                    buttons[row][col].config(text='M', bg='lightblue')
                else:  # '.'
                    buttons[row][col].config(text='', bg='SystemButtonFace')
                col = col + 1
            row = row + 1

    def update_hidden_boards(self):
        """
        Show current player's ships and hide the opponent's ships.
        """
        if self.current_player == 1:
            # Player 1 sees their own ships, Player 2's ships hidden
            self.show_board_ships(self.board1, self.p1_buttons)
            self.hide_board_ships(self.board2, self.p2_buttons)
        else:
            # Player 2 sees their own ships, Player 1's ships hidden
            self.show_board_ships(self.board2, self.p2_buttons)
            self.hide_board_ships(self.board1, self.p1_buttons)

    def handle_click(self, board_id, row, col):
        """
        This is called whenever any board button is clicked.

        board_id == 1 means the click was on Player 1's board.
        board_id == 2 means the click was on Player 2's board.
        """

        # If the game is over, ignore clicks
        if self.game_over:
            return

        # Players must shoot on the OTHER player's board
        if self.current_player == 1 and board_id == 1:
            self.status_label.config(text="Player 1, click Player 2's board to shoot.")
            return
        if self.current_player == 2 and board_id == 2:
            self.status_label.config(text="Player 2, click Player 1's board to shoot.")
            return

        # Decide which board is being shot AT
        if board_id == 1:
            target_board = self.board1
            target_buttons = self.p1_buttons
        else:  # board_id == 2
            target_board = self.board2
            target_buttons = self.p2_buttons

        result = target_board.apply_shot(row, col)

        if result == "repeat":
            self.status_label.config(text="That cell was already shot. Choose another.")
            return

        # Update the button text and color for this shot
        btn = target_buttons[row][col]
        if result == "hit":
            btn.config(text='H', bg='red')
            self.status_label.config(
                text="Player " + str(self.current_player) + " HIT a ship!"
            )
        elif result == "miss":
            btn.config(text='M', bg='lightblue')
            self.status_label.config(
                text="Player " + str(self.current_player) + " missed."
            )

        # Check if all ships on that board are sunk
        if target_board.all_ships_sunk():
            self.status_label.config(
                text="Player " + str(self.current_player) + " wins! All ships sunk."
            )
            self.game_over = True
            self.disable_all_buttons()
            return

        # If game not over, switch players
        if self.current_player == 1:
            self.current_player = 2
        else:
            self.current_player = 1

        # Update status text and hide/show ships appropriately
        self.update_status_text()
        self.update_hidden_boards()

    def disable_all_buttons(self):
        """
        Disable all buttons so no more clicks are possible after game over.
        """
        row_index = 0
        while row_index < BOARD_SIZE:
            col_index = 0
            while col_index < BOARD_SIZE:
                self.p1_buttons[row_index][col_index].config(state=tk.DISABLED)
                self.p2_buttons[row_index][col_index].config(state=tk.DISABLED)
                col_index = col_index + 1
            row_index = row_index + 1

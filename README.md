# Battleship Game

This is a simple 2-player Battleship game made with Python and Tkinter.

## Project Files

- `battleship_game.py` starts the game
- `constants.py` stores board size and ship sizes
- `board.py` contains the `Board` class
- `gui.py` contains the `BattleshipGUI` class

## How to Run

Make sure Python 3 is installed, then run:

```bash
python3 battleship_game.py
```

## How the Game Works

- The game uses an 8 x 8 board
- Each player gets ships of length 5, 4, and 3
- Players take turns clicking the other player's board
- Hits show as `H`
- Misses show as `M`
- The game ends when all ships on one board are sunk

## Notes

- This is a local pass-and-play game for 2 players on one computer
- Ship placement is random each time the game starts

import tkinter as tk

from gui import BattleshipGUI


def main():
    # Create the main window
    root = tk.Tk()

    # Create an instance of BattleshipGUI and pass the window into it
    BattleshipGUI(root)

    # Start the Tkinter event loop (keeps the window open and responsive)
    root.mainloop()


if __name__ == "__main__":
    main()

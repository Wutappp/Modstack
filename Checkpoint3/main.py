
# CSE 111 - Checkpoint 3
# ModStack Main Application

import tkinter as tk
from ui import ModStackUI


def main():

    root = tk.Tk()

    app = ModStackUI(root)

    root.mainloop()


if __name__ == "__main__":
    main()

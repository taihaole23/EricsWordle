import tkinter as tk
from tkinter import messagebox
from randwords import get_rand_word
from wordle import check_guess  # adjust the filename if needed

# --- constants ---
ROWS = 6  # for columns first need to know what the word is
BG = "#D3D3D3"
TILE_COLOR = "#A8A8A8"
TEXT_COLOR = "white"
COLOR_CORRECT = "#6aaa64"  # !
COLOR_PRESENT = "#c9b458"  # *
COLOR_ABSENT = "#787c7e"   # ^
#test
class WordleGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Wordle")
        self.root.config(bg=BG)
        title_label = tk.Label( #title
            root,
            text="WORDLE",
            font=("Helvetica", 36, "bold"),  # large bold font
            fg="black",
            bg=BG
        )
        title_label.pack(pady=35)

        # initialize state
        self.solution = get_rand_word().upper()
        self.COLS = len(self.solution)  #store in self
        self.row = 0
        self.col = 0
        self.guesses = [[""] * self.COLS for _ in range(ROWS)]

        # create grid of labels
        self.labels = []

        grid = tk.Frame(root, bg=BG)
        grid.pack(pady=20)

        for r in range(ROWS):
            row_labels = []
            for c in range(self.COLS):
                lbl = tk.Label(grid, text="", font=("Helvetica", 24, "bold"),
                               width=3, height=1, bg=TILE_COLOR, fg=TEXT_COLOR)
                lbl.grid(row=r, column=c, padx=5, pady=5)
                row_labels.append(lbl)
            self.labels.append(row_labels)

        # buttons
        buttons = tk.Frame(root, bg=BG)
        buttons.pack(pady=10)
        tk.Button(buttons, text="Enter", command=self.enter_guess).grid(row=0, column=0, padx=5)
        tk.Button(buttons, text="Backspace", command=self.backspace).grid(row=0, column=1, padx=5)
        tk.Button(buttons, text="Reset", command=self.reset).grid(row=0, column=2, padx=5)

        #bind keyboard
        root.bind("<Key>", self.keypress)

        #On-screen keyboard
        keyboard_frame = tk.Frame(root, bg=BG)
        keyboard_frame.pack(pady=10)

        keyboard_rows = [
            ['Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P'],
            ['A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L'],
            ['Z', 'X', 'C', 'V', 'B', 'N', 'M']
        ]

        for row in keyboard_rows:
            row_frame = tk.Frame(keyboard_frame, bg=BG)
            row_frame.pack()
            for key in row:
                btn = tk.Button(
                    row_frame, text=key, width=4, height=2,
                    command=lambda k=key: self.add_letter(k)
                )
                btn.pack(side="left", padx=2, pady=2)

        # Add enter and backspace to keyboard as well
        control_frame = tk.Frame(keyboard_frame, bg=BG)
        control_frame.pack(pady=5)


    def keypress(self, event):
        if event.keysym == "Return":
            self.enter_guess()
        elif event.keysym == "BackSpace":
            self.backspace()
        elif event.char.isalpha():
            self.add_letter(event.char.upper())

    def add_letter(self, ch):
        if self.col < self.COLS and self.row < ROWS:
            self.guesses[self.row][self.col] = ch
            self.labels[self.row][self.col].config(text=ch)
            self.col += 1

    def backspace(self):
        if self.col > 0:
            self.col -= 1
            self.guesses[self.row][self.col] = ""
            self.labels[self.row][self.col].config(text="")

    def enter_guess(self):
        if self.col < self.COLS:
            messagebox.showinfo("Error", f"Not enough letters! This word has {self.COLS} letters.")
            return

        guess = "".join(self.guesses[self.row])
        feedback = check_guess(guess, self.solution)

        # Disable keypresses temporarily during the animation
        self.root.unbind("<Key>")

        def reveal_tile(i=0): #revelas one at a time
            if i < len(feedback):
                symbol = feedback[i]

                # choose color for this tile
                if symbol == "!":
                    color = COLOR_CORRECT
                elif symbol == "*":
                    color = COLOR_PRESENT
                else:
                    color = COLOR_ABSENT

                # update the tile
                self.labels[self.row][i].config(bg=color)

                # schedule the next tile after 300 ms
                self.root.after(400, lambda: reveal_tile(i + 1))

            else:
                # after all tiles revealed → check win/loss
                if feedback.count("!") == self.COLS:
                    messagebox.showinfo("You Win!", f"Good job! The word was {self.solution}")
                    self.disable_input()
                    return
                else:
                    self.row += 1
                    self.col = 0
                    if self.row == ROWS:
                        messagebox.showinfo("Game Over", f"You lost! Word was {self.solution}")
                        self.disable_input()
                        return
                    # re-enable keyboard for next guess
                    self.root.bind("<Key>", self.keypress)

        # start the reveal animation
        reveal_tile()

    def disable_input(self):
        self.root.unbind("<Key>")

    def reset(self):
        self.solution = get_rand_word().upper()
        self.row, self.col = 0, 0
        self.guesses = [[""] * self.COLS for _ in range(ROWS)]
        for r in range(ROWS):
            for c in range(self.COLS):
                self.labels[r][c].config(text="", bg=TILE_COLOR)
        self.root.bind("<Key>", self.keypress)

if __name__ == "__main__":
    root = tk.Tk()
    app = WordleGUI(root)
    root.mainloop()
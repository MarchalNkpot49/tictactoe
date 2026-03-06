## tic_tac_toe.py
## Tic Tac Toe Game with Difficulty Levels - GUI Version
## Uses tkinter for the graphical interface

import random
import tkinter as tk
from tkinter import font as tkfont

# ======================== COLORS & THEME ========================
BG_COLOR = "#1a1a2e"
FRAME_BG = "#16213e"
CELL_BG = "#0f3460"
CELL_HOVER = "#1a4f8a"
CELL_DISABLED = "#0a2a4a"
X_COLOR = "#e94560"
O_COLOR = "#00d2ff"
TEXT_COLOR = "#eaeaea"
ACCENT_COLOR = "#e94560"
WIN_COLOR = "#00e676"
DRAW_COLOR = "#ffab00"
BUTTON_BG = "#0f3460"
BUTTON_HOVER = "#1a4f8a"
BUTTON_ACTIVE = "#e94560"


class TicTacToeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)

        # ---- Fonts ----
        self.title_font = tkfont.Font(family="Helvetica Neue", size=28, weight="bold")
        self.btn_font = tkfont.Font(family="Helvetica Neue", size=14, weight="bold")
        self.cell_font = tkfont.Font(family="Helvetica Neue", size=36, weight="bold")
        self.status_font = tkfont.Font(family="Helvetica Neue", size=16)
        self.small_font = tkfont.Font(family="Helvetica Neue", size=12)

        # ---- Game state ----
        self.player_mark = "X"
        self.ai_mark = "O"
        self.difficulty = "1"
        self.board = [[" "] * 3 for _ in range(3)]
        self.current_turn = "player"
        self.game_over = False
        self.buttons = [[None] * 3 for _ in range(3)]

        # ---- Build start screen ----
        self.container = tk.Frame(root, bg=BG_COLOR)
        self.container.pack(padx=30, pady=30)
        self._show_start_screen()

    # ===================== START SCREEN =====================
    def _show_start_screen(self):
        for w in self.container.winfo_children():
            w.destroy()

        # Title
        tk.Label(
            self.container, text="Tic Tac Toe",
            font=self.title_font, fg=ACCENT_COLOR, bg=BG_COLOR
        ).pack(pady=(0, 5))

        tk.Label(
            self.container, text="CS Project",
            font=self.small_font, fg="#777", bg=BG_COLOR
        ).pack(pady=(0, 25))

        # ---- Choose Mark ----
        tk.Label(
            self.container, text="Choose your mark",
            font=self.status_font, fg=TEXT_COLOR, bg=BG_COLOR
        ).pack(pady=(0, 10))

        mark_frame = tk.Frame(self.container, bg=BG_COLOR)
        mark_frame.pack(pady=(0, 20))

        self.mark_var = tk.StringVar(value="X")
        for mark, color in [("X", X_COLOR), ("O", O_COLOR)]:
            rb = tk.Radiobutton(
                mark_frame, text=mark, variable=self.mark_var, value=mark,
                font=self.btn_font, fg=color, bg=BG_COLOR,
                selectcolor=FRAME_BG, activebackground=BG_COLOR,
                activeforeground=color, indicatoron=0,
                width=5, height=1, bd=0, relief="flat",
                padx=15, pady=8
            )
            rb.pack(side="left", padx=8)

        # ---- Choose Difficulty ----
        tk.Label(
            self.container, text="Choose difficulty",
            font=self.status_font, fg=TEXT_COLOR, bg=BG_COLOR
        ).pack(pady=(10, 10))

        self.diff_var = tk.StringVar(value="1")
        diff_frame = tk.Frame(self.container, bg=BG_COLOR)
        diff_frame.pack(pady=(0, 25))

        difficulties = [
            ("Easy", "1", "#00e676"),
            ("Medium", "2", "#ffab00"),
            ("Hard", "3", "#e94560"),
        ]
        for label, val, color in difficulties:
            rb = tk.Radiobutton(
                diff_frame, text=label, variable=self.diff_var, value=val,
                font=self.small_font, fg=color, bg=BG_COLOR,
                selectcolor=FRAME_BG, activebackground=BG_COLOR,
                activeforeground=color, indicatoron=0,
                width=8, bd=0, relief="flat", padx=10, pady=6
            )
            rb.pack(side="left", padx=6)

        # ---- Start Button ----
        start_btn = tk.Button(
            self.container, text="Start Game", font=self.btn_font,
            fg="white", bg=ACCENT_COLOR, activebackground="#c33650",
            activeforeground="white", bd=0, relief="flat",
            padx=30, pady=10, cursor="hand2",
            command=self._start_game
        )
        start_btn.pack(pady=(5, 0))

    # ===================== GAME SCREEN =====================
    def _start_game(self):
        self.player_mark = self.mark_var.get()
        self.ai_mark = "O" if self.player_mark == "X" else "X"
        self.difficulty = self.diff_var.get()
        self.board = [[" "] * 3 for _ in range(3)]
        self.current_turn = "player"
        self.game_over = False

        for w in self.container.winfo_children():
            w.destroy()

        # Title bar
        level_names = {"1": "Easy", "2": "Medium", "3": "Hard"}
        header = tk.Frame(self.container, bg=BG_COLOR)
        header.pack(pady=(0, 10))
        tk.Label(
            header, text="Tic Tac Toe",
            font=self.title_font, fg=ACCENT_COLOR, bg=BG_COLOR
        ).pack()
        tk.Label(
            header,
            text=f"You: {self.player_mark}  •  AI: {self.ai_mark}  •  {level_names[self.difficulty]}",
            font=self.small_font, fg="#888", bg=BG_COLOR
        ).pack()

        # Status label
        self.status_label = tk.Label(
            self.container, text="Your turn!",
            font=self.status_font, fg=TEXT_COLOR, bg=BG_COLOR
        )
        self.status_label.pack(pady=(10, 10))

        # Board grid
        board_frame = tk.Frame(self.container, bg=BG_COLOR, padx=4, pady=4)
        board_frame.pack()

        for r in range(3):
            for c in range(3):
                btn = tk.Button(
                    board_frame, text=" ", font=self.cell_font,
                    width=3, height=1,
                    fg=TEXT_COLOR, bg=CELL_BG,
                    activebackground=CELL_HOVER, activeforeground="white",
                    bd=0, relief="flat", cursor="hand2",
                    command=lambda row=r, col=c: self._on_cell_click(row, col)
                )
                btn.grid(row=r, column=c, padx=4, pady=4)
                btn.bind("<Enter>", lambda e, b=btn: self._on_hover(b, True))
                btn.bind("<Leave>", lambda e, b=btn: self._on_hover(b, False))
                self.buttons[r][c] = btn

        # Bottom buttons
        bottom = tk.Frame(self.container, bg=BG_COLOR)
        bottom.pack(pady=(15, 0))

        self.play_again_btn = tk.Button(
            bottom, text="Play Again", font=self.small_font,
            fg="white", bg=BUTTON_BG, activebackground=BUTTON_HOVER,
            activeforeground="white", bd=0, relief="flat",
            padx=18, pady=6, cursor="hand2",
            command=self._show_start_screen
        )
        self.play_again_btn.pack(side="left", padx=6)

        quit_btn = tk.Button(
            bottom, text="Quit", font=self.small_font,
            fg="white", bg="#333", activebackground="#555",
            activeforeground="white", bd=0, relief="flat",
            padx=18, pady=6, cursor="hand2",
            command=self.root.quit
        )
        quit_btn.pack(side="left", padx=6)

    # ===================== HOVER EFFECT =====================
    def _on_hover(self, btn, entering):
        if btn["text"] == " " and not self.game_over:
            btn.configure(bg=CELL_HOVER if entering else CELL_BG)

    # ===================== CELL CLICK =====================
    def _on_cell_click(self, row, col):
        if self.game_over or self.current_turn != "player":
            return
        if self.board[row][col] != " ":
            return

        # Place player's mark
        self.board[row][col] = self.player_mark
        color = X_COLOR if self.player_mark == "X" else O_COLOR
        self.buttons[row][col].configure(
            text=self.player_mark, fg=color,
            bg=CELL_DISABLED, cursor="arrow"
        )

        # Check for end of game
        if self._check_end_after_move(self.player_mark):
            return

        # Switch to AI
        self.current_turn = "computer"
        self.status_label.configure(text="Computer thinking...", fg="#ffab00")
        self.root.after(350, self._ai_turn)

    # ===================== AI TURN =====================
    def _ai_turn(self):
        if self.game_over:
            return

        if self.difficulty == "1":
            row, col = self._ai_easy()
        elif self.difficulty == "2":
            row, col = self._ai_medium()
        else:
            row, col = self._ai_hard()

        self.board[row][col] = self.ai_mark
        color = X_COLOR if self.ai_mark == "X" else O_COLOR
        self.buttons[row][col].configure(
            text=self.ai_mark, fg=color,
            bg=CELL_DISABLED, cursor="arrow"
        )

        if self._check_end_after_move(self.ai_mark):
            return

        self.current_turn = "player"
        self.status_label.configure(text="Your turn!", fg=TEXT_COLOR)

    # ===================== END-OF-MOVE CHECK =====================
    def _check_end_after_move(self, mark):
        if self._check_winner(mark):
            self.game_over = True
            if mark == self.player_mark:
                self.status_label.configure(text="🎉 You win!", fg=WIN_COLOR)
            else:
                self.status_label.configure(text="😢 Computer wins!", fg=ACCENT_COLOR)
            self._highlight_winner(mark)
            self._disable_all()
            return True
        if self._is_board_full():
            self.game_over = True
            self.status_label.configure(text="🤝 It's a draw!", fg=DRAW_COLOR)
            self._disable_all()
            return True
        return False

    def _disable_all(self):
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].configure(cursor="arrow")

    def _highlight_winner(self, mark):
        # Find and highlight the winning line
        lines = []
        for r in range(3):
            lines.append([(r, 0), (r, 1), (r, 2)])
        for c in range(3):
            lines.append([(0, c), (1, c), (2, c)])
        lines.append([(0, 0), (1, 1), (2, 2)])
        lines.append([(0, 2), (1, 1), (2, 0)])

        for line in lines:
            if all(self.board[r][c] == mark for r, c in line):
                for r, c in line:
                    self.buttons[r][c].configure(bg="#1b5e20", fg=WIN_COLOR)
                break

    # ===================== GAME LOGIC =====================
    def _check_winner(self, player):
        b = self.board
        for row in range(3):
            if b[row][0] == b[row][1] == b[row][2] == player:
                return True
        for col in range(3):
            if b[0][col] == b[1][col] == b[2][col] == player:
                return True
        if b[0][0] == b[1][1] == b[2][2] == player:
            return True
        if b[0][2] == b[1][1] == b[2][0] == player:
            return True
        return False

    def _is_board_full(self):
        return all(self.board[r][c] != " " for r in range(3) for c in range(3))

    def _get_empty_cells(self):
        return [(r, c) for r in range(3) for c in range(3) if self.board[r][c] == " "]

    # ===================== AI STRATEGIES =====================
    def _ai_easy(self):
        return random.choice(self._get_empty_cells())

    def _ai_medium(self):
        b = self.board
        # Try to win
        for r, c in self._get_empty_cells():
            b[r][c] = self.ai_mark
            if self._check_winner(self.ai_mark):
                b[r][c] = " "
                return (r, c)
            b[r][c] = " "
        # Try to block
        for r, c in self._get_empty_cells():
            b[r][c] = self.player_mark
            if self._check_winner(self.player_mark):
                b[r][c] = " "
                return (r, c)
            b[r][c] = " "
        return self._ai_easy()

    def _minimax(self, is_maximizing):
        b = self.board
        if self._check_winner(self.ai_mark):
            return 10
        if self._check_winner(self.player_mark):
            return -10
        if self._is_board_full():
            return 0

        if is_maximizing:
            best = -1000
            for r, c in self._get_empty_cells():
                b[r][c] = self.ai_mark
                best = max(best, self._minimax(False))
                b[r][c] = " "
            return best
        else:
            best = 1000
            for r, c in self._get_empty_cells():
                b[r][c] = self.player_mark
                best = min(best, self._minimax(True))
                b[r][c] = " "
            return best

    def _ai_hard(self):
        best_score = -1000
        best_move = None
        for r, c in self._get_empty_cells():
            self.board[r][c] = self.ai_mark
            score = self._minimax(False)
            self.board[r][c] = " "
            if score > best_score:
                best_score = score
                best_move = (r, c)
        return best_move


# ===================== RUN THE APP =====================
if __name__ == "__main__":
    root = tk.Tk()
    # Center the window on screen
    root.update_idletasks()
    app = TicTacToeApp(root)
    root.update_idletasks()
    w = root.winfo_reqwidth()
    h = root.winfo_reqheight()
    x = (root.winfo_screenwidth() // 2) - (w // 2)
    y = (root.winfo_screenheight() // 2) - (h // 2)
    root.geometry(f"+{x}+{y}")
    root.mainloop()

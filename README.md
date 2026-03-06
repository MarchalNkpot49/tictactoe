# Tic Tac Toe — GUI Version

A modern, dark-themed Tic Tac Toe game with AI opponent and three difficulty levels, built with Python and tkinter.

---

## Features

- **Choose your mark** — Play as X or O
- **3 AI difficulty levels:**
  - 🟢 **Easy** — AI plays randomly
  - 🟡 **Medium** — AI blocks your moves and tries to win
  - 🔴 **Hard** — Unbeatable AI using the Minimax algorithm
- Highlighted winning line when the game ends
- Hover effects and smooth UI transitions
- Play Again / Quit buttons

---

## Requirements

- Python 3.x
- `tkinter` (included with Python by default)

> **Linux users:** If tkinter is missing, run:
> ```bash
> sudo apt-get install python3-tk
> ```

---

## How to Run

```bash
python tic_tac_toe.py
```

No installation or pip packages needed.

---

## How to Play

1. Launch the app
2. Choose your mark (X or O) and difficulty level
3. Click **Start Game**
4. Click any cell to place your mark
5. The AI responds automatically
6. First to get 3 in a row wins!

---

## AI Logic

| Difficulty | Strategy |
|------------|----------|
| Easy | Random move |
| Medium | Win if possible, otherwise block player, otherwise random |
| Hard | Minimax algorithm — plays perfectly |

---

## 📁 File Structure

```
tic_tac_toe/
├── tic_tac_toe.py      # Main application
└── requirements.txt    # Dependencies (none external)
```

---

## 📄 License

This project was created as a CS learning project.

# Task 2 — Tic-Tac-Toe AI

An **unbeatable** Tic-Tac-Toe AI powered by the **Minimax algorithm with
Alpha-Beta Pruning**. The AI explores the game tree, assigns scores to
terminal states (win/lose/draw), and back-propagates optimal moves.
It never loses — the best a human can do is draw.

## Preview

<p align="center">
  <img src="./screenshot.png" alt="Tic-Tac-Toe preview" width="500"/>
</p>

## Tools & Libraries used

| Tool | Why |
|------|-----|
| **Python 3.9+** | Base language |
| **Flask** | HTTP server for the demo UI |
| **HTML + JS** | Minimal frontend, no build step |

**No third-party ML libraries.** The intelligence is pure algorithmic.

## Concepts

### Minimax
A recursive algorithm for two-player, zero-sum games. The AI (maximiser)
assumes the human (minimiser) also plays optimally, and picks the move
that maximises the worst-case outcome.

### Alpha-Beta Pruning
An optimisation over minimax that skips branches which cannot possibly
influence the final decision:
- **α** — best value the maximiser can guarantee so far.
- **β** — best value the minimiser can guarantee so far.
- When `β ≤ α`, prune (stop exploring that branch).

For 3×3 Tic-Tac-Toe this reduces the search from ~549,946 states to
about 30,000 — an ~18× speedup.

### Depth-adjusted scoring
Terminal states return `10 − depth` (win sooner is better) or `depth − 10`
(lose later is better). Draws return `0`.

## How to run

```bash
cd Task-2-TicTacToe
pip install flask
python app.py
```

Then open <http://localhost:5002>.

## Core algorithm

```python
def minimax(board, is_max, ai, human, alpha, beta, depth):
    winner = check_winner(board)
    if winner == ai:    return 10 - depth
    if winner == human: return depth - 10
    if winner == "draw": return 0

    if is_max:
        best = -inf
        for move in empty_cells:
            board[move] = ai
            score = minimax(board, False, ai, human, alpha, beta, depth+1)
            board[move] = ""
            best = max(best, score); alpha = max(alpha, best)
            if beta <= alpha: break        # α-β prune
        return best
    else:
        best = inf
        for move in empty_cells:
            board[move] = human
            score = minimax(board, True, ai, human, alpha, beta, depth+1)
            board[move] = ""
            best = min(best, score); beta = min(beta, best)
            if beta <= alpha: break        # α-β prune
        return best
```

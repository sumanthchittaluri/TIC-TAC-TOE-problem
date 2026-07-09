"""
Task 2 — Tic-Tac-Toe AI (Minimax + Alpha-Beta Pruning)
Standalone Flask app. Run: `python app.py` then open http://localhost:5002
"""
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder="static", static_url_path="")


def check_winner(b):
    lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,c,d in lines:
        if b[a] and b[a] == b[c] == b[d]:
            return b[a]
    if all(x != "" for x in b):
        return "draw"
    return None


def minimax(b, is_max, ai, human, alpha, beta, depth, counter):
    counter[0] += 1
    w = check_winner(b)
    if w is not None:
        if w == ai: return 10 - depth
        if w == human: return depth - 10
        return 0
    if is_max:
        best = -float("inf")
        for i in range(9):
            if b[i] == "":
                b[i] = ai
                s = minimax(b, False, ai, human, alpha, beta, depth+1, counter)
                b[i] = ""
                best = max(best, s); alpha = max(alpha, best)
                if beta <= alpha: break
        return best
    else:
        best = float("inf")
        for i in range(9):
            if b[i] == "":
                b[i] = human
                s = minimax(b, True, ai, human, alpha, beta, depth+1, counter)
                b[i] = ""
                best = min(best, s); beta = min(beta, best)
                if beta <= alpha: break
        return best


def best_move(b, ai, human):
    counter = [0]; best = -float("inf"); move = -1
    for i in range(9):
        if b[i] == "":
            b[i] = ai
            s = minimax(b, False, ai, human, -float("inf"), float("inf"), 0, counter)
            b[i] = ""
            if s > best: best, move = s, i
    return move, counter[0]


@app.route("/")
def index():
    return send_from_directory("static", "index.html")


@app.post("/move")
def move():
    data = request.get_json(force=True)
    board = list(data["board"])
    human = data.get("human", "X"); ai = data.get("ai", "O")
    w = check_winner(board)
    if w is not None:
        return jsonify({"board": board, "ai_move": None, "winner": w, "nodes": 0})
    m, nodes = best_move(board, ai, human)
    if m >= 0: board[m] = ai
    return jsonify({"board": board, "ai_move": m, "winner": check_winner(board), "nodes": nodes})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)

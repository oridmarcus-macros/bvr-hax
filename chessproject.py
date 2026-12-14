import chess
import chess.pgn
from chessdotcom import ChessDotComClient
import io
import requests
import time
from urllib.parse import urljoin

username = "laciille"
client = ChessDotComClient(user_agent="MyChessApp/1.0 (contact@example.com)")

archives = client.get_player_game_archives(username).json["archives"]
latest_games = requests.get(archives[-1], headers={"User-Agent": "MyChessApp/1.0"}).json()["games"]
last_pgn = latest_games[-1]["pgn"]

game = chess.pgn.read_game(io.StringIO(last_pgn))
eval_url = urljoin("https://chess-api.com", "/v1")

print(f"Analyzing game: {game.headers.get('White')} vs {game.headers.get('Black')}\n")

for move_num, node in enumerate(game.mainline(), start=1):
    board = node.board()
    if board.is_game_over():
        break

    res = requests.post(eval_url, json={"fen": board.fen(), "depth": 12})
    if res.status_code != 200:
        print(f"Stopped at ply {move_num} — Status {res.status_code}: {res.text[:200]}")
        break

    data = res.json()
    print(f"Ply {move_num:2d} | Played: {node.san():6s} | Eval: {str(data.get('eval')):6s} | Best reply: {data.get('san')}")
    time.sleep(0.5)


import requests


base_url = "https://chess-api.com/v1"

def get_move_rating(move_sequence):
    for str in move_sequence:
        current_move = str
        evaluation = eval.move_sequence[str]
        print(evaluation)

move_sequence = [
    ("d2", "d4"),
    ("e7", "e5"),
    ("d4", "e5"),
    ("d8", "h4"),
    ("h2", "h3"),
    ("f8", "b4"),
    ("c1", "d2"),
    ("b4", "c5"),
    ("b1", "c3"),
    ("h4", "f2"),
]

get_move_rating(move_sequence)
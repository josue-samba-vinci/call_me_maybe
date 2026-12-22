from src.utils import read_file


def load_vocab(path: str) -> dict[int, str]:
    token_and_id = read_file(path)
    id_and_token: dict[int, str] = {}
    for word, number in token_and_id.items():
        id_and_token[number] = word
    return id_and_token

from src.utils import read_file


def load_vocab(path: str) -> dict[int, str]:
    token_and_id = read_file(path)
    id_and_token: dict[int, str] = {}
    for word, number in token_and_id.items():
        id_and_token[number] = word
    return id_and_token



def byte_decoder() -> dict[str, int]:
    numbers: list[int] = (
        list(range(33, 127)) 
        + list(range(161, 173)) 
        + list(range(174, 256)))
    table: dict[str, int] = {}
    count: int = 0
    for number in range(256):
        if number in numbers:
            table[chr(number)] = number
        else:
            table[chr(256 + count)] = number
            count += 1
    return table



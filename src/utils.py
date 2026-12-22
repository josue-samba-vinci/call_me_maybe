import json
from typing import Any


def read_file(path: str) -> Any:
    with open(path, "r") as f:
        return json.load(f)

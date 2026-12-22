import sys
import json
from typing import Any
from pydantic import ValidationError
from src.models import Prompt, Function


def arg_parser() -> dict[str, str] | None:
    relation: dict[str, str] = {
        "--functions_definition":
        "data/input/functions_definition.json",
        "--input": "data/input/function_calling_tests.json",
        "--output": "data/output/function_calls.json"}
    # print(relation)
    if len(sys.argv) > 1:
        contained: list[str] = []
        i: int = 1
        while (i < len(sys.argv)):
            if not flag(sys.argv[i]):
                print(f"{sys.argv[i]} is not an accepted flag")
                return None
            if sys.argv[i] in contained:
                print(f"{sys.argv[i]} is a duplicate")
                return None
            if i + 1 >= len(sys.argv):
                print("At least one flag doesn't have a value attached to it",
                      file=sys.stderr)
                return None
            if flag(sys.argv[i+1]):
                print("Please put the flags after uv run python3 -m src")
                print("--functions_definition <function_definition_file>")
                print("--input <input_file>")
                print("--output <output_file>")
                return None
            else:
                relation[sys.argv[i]] = sys.argv[i+1]
                contained.append(sys.argv[i])
                i += 2
    return relation


def flag(arg: str) -> bool:
    flags: list[str] = ["--functions_definition",
                        "--input",
                        "--output"]
    if arg not in flags:
        return False
    return True


def read_file(path: str) -> Any:
    with open(path, "r") as f:
        return json.load(f)


def main() -> None:
    args = arg_parser()
    if args is None:
        sys.exit(1)
    try:
        prompts_data = read_file(args["--input"])
        functions_data = read_file(
            args["--functions_definition"])
    except (OSError, json.JSONDecodeError, UnicodeDecodeError) as e:
        print(f"Error while reading the arguments : {e}", file=sys.stderr)
        sys.exit(1)
    try:
        arg: str = ""
        prompts = []
        if not isinstance(prompts_data, list):
            arg = args["--input"]
            print(f"{arg} is not a list", file=sys.stderr)
            sys.exit(1)
        for item in prompts_data:
            prompts.append(Prompt.model_validate(item))
        functions = []
        if not isinstance(functions_data, list):
            arg = args["--functions_definition"]
            print(f"{arg} is not a list", file=sys.stderr)
            sys.exit(1)
        for item in functions_data:
            functions.append(Function.model_validate(item))
    except ValidationError as e:
        print(f"One of the element is not a dict : {e}", file=sys.stderr)
        sys.exit(1)
    print(prompts)
    print(functions)


if __name__ == "__main__":
    main()

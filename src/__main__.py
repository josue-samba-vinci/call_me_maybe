import sys
import typing

def arg_parser() -> dict[str, str] | None:
    relation: dict[str, str] = {"--functions_definition": 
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
            if flag(sys.argv[i+1]):
                    print("Please put the flags after uv run python3 -m src")
                    print("--functions_definition <function_definition_file>")
                    print("--input <input_file>")
                    print("--output <output_file>")
                    return None
            if i + 1 >= len(sys.argv):
                print("At least one flag doesn't have a value attached to it",
                                      file=sys.stderr)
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

def read_file() -> None:
    if len(sys.argv) == 1:
        try:
            f: typing.IO[str] = open("data/function_calling_tests.json", "r")
        except OSError as e:
            print("Error opening the file '/data/function_calling_tests.json':"
                   f"{e}")
        try:
            content = f.read()
        except (UnicodeDecodeError, Exception, BaseException) as e:
            print(f"Error reading the file '/data/function_calling_tests.json' : {e}")

def main() -> None:


if __name__ = "__main__":
    main() 
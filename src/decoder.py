from src.models import Function


def build_prompt(request: str, functions: list[Function]) -> str:
    text = "You are a function calling assistant. Available functions:\n"
    for function in functions:
        text += f"- {function.name}: {function.description}\n"
    text += f"User request: {request}\n"
    text += 'Answer: {"name": "'
    return text

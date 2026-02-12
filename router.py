import re
from tools.memory import tool_save_memory, tool_get_memory
from tools.calculator import tool_calculate

#Intent Detection

def detect_intent(prompt: str):

    p = prompt.lower()

    if any(w in p for w in ["remember", "save", "store"]):
        return "memory_save"

    if any(w in p for w in ["what is my", "recall"]):
        return "memory_read"

    if any(w in p for w in ["what is", "calculate", "compute"]):
        return "calculator"

    return "unknown"


# Extract Math

def extract_math(prompt: str):

    p = prompt.lower()

    replacements = {
        "plus": "+",
        "minus": "-",
        "times": "*",
        "multiplied by": "*",
        "divided by": "/"
    }

    for word, sym in replacements.items():
        p = p.replace(word, sym)

    p = re.sub(r"what is|calculate|compute", "", p)

    expr = re.findall(r"[0-9+\-*/(). ]+", p)

    return "".join(expr).strip()


# Extract Memory Save

def extract_memory_save(prompt: str):

    p = prompt.lower()
    p = re.sub(r"remember|save|store", "", p).strip()

    if " is " not in p:
        return None, None

    key, value = p.split(" is ", 1)

    key = key.replace("my", "").strip()
    value = value.capitalize()

    return key, value


# Extract Memory Read

def extract_memory_read(prompt: str):

    p = prompt.lower()

    p = re.sub(r"what is my|recall", "", p)
    p = p.replace("?", "").strip()

    return p


# Agent Router

def route_prompt(prompt: str):

    intent = detect_intent(prompt)

    if intent == "calculator":

        expr = extract_math(prompt)
        result = tool_calculate(expr)

        return "calculator", expr, result


    if intent == "memory_save":

        key, value = extract_memory_save(prompt)

        if not key:
            return "error", None, {"error": "Invalid memory format"}

        result = tool_save_memory(key, value)

        return "memory_save", key, result


    if intent == "memory_read":

        key = extract_memory_read(prompt)
        result = tool_get_memory(key)

        return "memory_read", key, result


    return "error", None, {"error": "I do not have a tool for that."}

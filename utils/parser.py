import re


_CALL_PATTERN = re.compile(
    r"^CALL_FUNCTION:(add_numbers|subtract_numbers):"
    r"num1=([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?),"
    r"num2=([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)$"
)


def parse_function_call(text):
    """
    Parse a complete function call in the required response format.

    Returns a (function_name, parameters) tuple, or (None, None) when the
    response is conversational or is not a valid function call.
    """
    if not isinstance(text, str):
        return None, None

    match = _CALL_PATTERN.fullmatch(text.strip())
    if match is None:
        return None, None

    function_name, num1, num2 = match.groups()
    return function_name, {"num1": num1, "num2": num2}

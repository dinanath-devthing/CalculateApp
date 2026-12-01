from google import genai

from utils.calculator import add_numbers, subtract_numbers
from utils.config import SYSTEM_PROMPT, get_api_key, get_model_name
from utils.parser import parse_function_call


class CalculatorAssistant:
    def __init__(self, api_key=None, model_name=None, client=None):
        resolved_api_key = get_api_key(api_key)
        if not resolved_api_key:
            raise ValueError(
                "No Gemini API key found. Set API_KEY or GEMINI_API_KEY in your "
                ".env file, or pass api_key explicitly."
            )

        self.model_name = model_name or get_model_name()
        self.client = (
            client if client is not None else genai.Client(api_key=resolved_api_key)
        )
        self._calculations = {
            "add_numbers": (add_numbers, "+"),
            "subtract_numbers": (subtract_numbers, "-"),
        }

    def handle_function_call(self, function_name, parameters):
        """Validate and execute a supported calculator function."""
        calculation = self._calculations.get(function_name)
        if calculation is None:
            return "I can only perform addition and subtraction."

        function, operator = calculation
        try:
            num1 = float(parameters["num1"])
            num2 = float(parameters["num2"])
            result = function(num1, num2)
        except (KeyError, TypeError, ValueError, ArithmeticError) as error:
            return "I couldn't complete that calculation: {}".format(error)

        return "The result of {} {} {} is {}".format(num1, operator, num2, result)

    def chat(self, user_input):
        """Ask Gemini whether the input needs a calculation or a conversational reply."""
        fullprompt = "{}\n\nUser: {}".format(SYSTEM_PROMPT, user_input)
        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=fullprompt,
            )
            response_text = getattr(response, "text", None)
        except Exception as error:
            return "I couldn't contact Gemini: {}".format(error)

        if not response_text or not response_text.strip():
            return "I'm sorry, I didn't receive a response. Please try again."

        function_name, parameters = parse_function_call(response_text)
        if function_name:
            return self.handle_function_call(function_name, parameters)
        return response_text.strip()


def answer_math_query(query, assistant=None):
    """Convenient wrapper for a single calculator query."""
    try:
        assistant = assistant or CalculatorAssistant()
    except ValueError as error:
        return "Calculator setup error: {}".format(error)
    return assistant.chat(query)


def main():
    print("Simple Calculator Assistant")
    print("Ask for addition or subtraction, or type 'quit' to exit.")
    print("=" * 50)

    try:
        assistant = CalculatorAssistant()
    except ValueError as error:
        print("Calculator setup error: {}".format(error))
        return

    while True:
        try:
            user_input = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if user_input.lower() in {"quit", "exit"}:
            print("Goodbye!")
            break
        if not user_input:
            continue

        print("Assistant: {}".format(assistant.chat(user_input)))


if __name__ == "__main__":
    main()

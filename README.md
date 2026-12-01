# CalculateApp

A Python calculator assistant powered by Google Gemini. Ask it conversationally to perform addition or subtraction.

## Requirements

- Python 3.8 or later
- A Google Gemini API key

## Setup

1. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Create a `.env` file in the project root and add your API key:

   ```env
   GEMINI_API_KEY=your_api_key
   ```

   Optionally set `GEMINI_MODEL` to choose a model. The default is `gemini-3.1-flash-lite`.

3. Run the assistant:

   ```bash
   python main.py
   ```

Ask for an addition or subtraction, for example, “What is 5 plus 3?” Type `quit` or `exit` to stop.

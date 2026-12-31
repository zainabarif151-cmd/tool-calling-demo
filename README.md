# First Tool-Calling Agent (Gemini API)

A minimal Python demo showing how Gemini requests a local Python tool call (`lookup_order_status`), receives the function output, and generates a grounded answer.

## What Is a Tool Call?
Instead of guessing from training data, the model returns a structured function-call request matching a JSON schema you provide. Your Python code runs the function locally, sends the result back as a function response, and the model writes the final reply.

## How to Run
1. Create and activate a virtual environment.
2. Install dependencies: `pip install google-genai python-dotenv`
3. Add `GEMINI_API_KEY=your_key_here` to `.env` (already ignored in `.gitignore`).
4. Run `python main.py`.

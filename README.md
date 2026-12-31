# First Tool-Calling Agent (Gemini API)

A minimal Python demo showing how Gemini requests a local Python tool call (`lookup_order_status`), receives the function output, and generates a grounded answer.

## What Is a Tool Call?
Instead of guessing from training data, the model returns a structured function-call request matching a JSON schema you provide. Your Python code runs the function locally, sends the result back as a function response, and the model writes the final reply.

## How to Run
1. Create and activate a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Add `GEMINI_API_KEY=your_key_here` to `.env` (already ignored in `.gitignore`).
4. Run `python main.py`.

## Sample Output
<pre>
--- User: What's the status of order A123? ---
[RAW TOOL CALL] name=lookup_order_status, args={'order_id': 'A123'}
[PYTHON TOOL RESULT] {'order_id': 'A123', 'status': 'Shipped', 'carrier': 'FedEx', 'eta': 'Tomorrow'}
[FINAL ANSWER] Order A123 has been shipped via FedEx and is expected to arrive tomorrow.

--- User: What's the status of order Z999? ---
[RAW TOOL CALL] name=lookup_order_status, args={'order_id': 'Z999'}
[PYTHON TOOL RESULT] {'order_id': 'Z999', 'error': 'not found'}
[FINAL ANSWER] I'm sorry, but I couldn't find an order with the ID "Z999". Could you please double-check the order number and try again?
</pre>

# First Tool-Calling Agent (Gemini API)

A beginner-friendly Python project demonstrating how an AI model uses function calling to retrieve information from a local Python function.

## Project Features

- Gemini function calling
- Custom Python tool: `lookup_order_status()`
- JSON schema for tool declaration
- Python function execution
- Tool response sent back to Gemini
- Handles valid and unknown order IDs

## What Is a Tool Call?

A tool call allows an AI model to request that an external function be executed. In this project, Gemini requests a Python function to look up an order, receives its result, and generates a natural-language answer.

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- python-dotenv
- JSON Schema

## How to Run

1. Clone this repository.
2. Install dependencies:

   `pip install -r requirements.txt`

3. Create a `.env` file in the project folder.
4. Add your API key:

   `GEMINI_API_KEY=your_key_here`

5. Run:

   `python main.py`

**Security:** Never upload your `.env` file or expose your API key on GitHub.

## Sample Test Results

### Test 1: Valid Order — A123

- Status: Shipped
- Carrier: FedEx
- ETA: Tomorrow

### Test 2: Unknown Order — Z999

- Result: Order not found
- Gemini correctly reports that the order ID could not be found.

### Test 3: Out for Delivery — E202

- Status: Out for Delivery
- Carrier: DHL
- ETA: Today by 8 PM

## Actual Tool-Calling Execution

The following output demonstrates how Gemini requests the Python tool, how Python executes it, and how Gemini generates the final answer.

```text

--- User: What's the status of order A123? ---
[RAW TOOL CALL] name=lookup_order_status, args={'order_id': 'A123'}
[PYTHON TOOL RESULT] {'order_id': 'A123', 'status': 'Shipped', 'carrier': 'FedEx', 'eta': 'Tomorrow'}
[FINAL ANSWER] Order A123 has been shipped via FedEx and is expected to arrive tomorrow.

--- User: What's the status of order Z999? ---
[RAW TOOL CALL] name=lookup_order_status, args={'order_id': 'Z999'}
[PYTHON TOOL RESULT] {'order_id': 'Z999', 'error': 'not found'}
[FINAL ANSWER] I couldn't find an order with the ID "Z999". Could you please double-check the order number and try again?

--- User: What's the status of order E202? ---
[RAW TOOL CALL] name=lookup_order_status, args={'order_id': 'E202'}
[PYTHON TOOL RESULT] {'order_id': 'E202', 'status': 'Out for Delivery', 'carrier': 'DHL', 'eta': 'Today by 8 PM'}
[FINAL ANSWER] Order E202 is currently **Out for Delivery** with DHL, and it is expected to arrive today by 8 PM.
```
```

## Learning Outcomes

- Defining tools for an AI model
- Using Gemini function calling
- Connecting an LLM with Python functions
- Processing structured arguments and tool responses
- Building a simple tool-calling AI agent

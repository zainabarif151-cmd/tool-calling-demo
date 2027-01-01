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

## Learning Outcomes

- Defining tools for an AI model
- Using Gemini function calling
- Connecting an LLM with Python functions
- Processing structured arguments and tool responses
- Building a simple tool-calling AI agent

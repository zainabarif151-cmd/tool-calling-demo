import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

ORDERS = {
    "A123": {"status": "Shipped", "carrier": "FedEx", "eta": "Tomorrow"},
    "B456": {"status": "Processing", "carrier": "Pending", "eta": "3-5 days"},
    "C789": {"status": "Delivered", "carrier": "UPS", "eta": "Delivered yesterday"},
    "D101": {"status": "Cancelled", "carrier": "N/A", "eta": "N/A"},
    "E202": {"status": "Out for Delivery", "carrier": "DHL", "eta": "Today by 8 PM"},
    "F303": {"status": "Delayed", "carrier": "USPS", "eta": "2 days late"},
}


def lookup_order_status(order_id: str) -> dict:
    order = ORDERS.get(order_id.upper())
    if not order:
        return {"order_id": order_id, "error": "not found"}
    return {"order_id": order_id.upper(), **order}


TOOL_REGISTRY = {
    "lookup_order_status": lookup_order_status,
}

lookup_order_declaration = {
    "name": "lookup_order_status",
    "description": "Look up the current shipping status of an order by its order ID.",
    "parameters": {
        "type": "OBJECT",
        "properties": {
            "order_id": {
                "type": "STRING",
                "description": "The unique order identifier, e.g., A123",
            }
        },
        "required": ["order_id"],
    },
}

config = types.GenerateContentConfig(
    tools=[types.Tool(function_declarations=[lookup_order_declaration])]
)


def ask_agent(user_message: str):
    print(f"\n--- User: {user_message} ---")

    contents = [
        types.Content(role="user", parts=[types.Part.from_text(text=user_message)])
    ]
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=contents,
        config=config,
    )

    function_calls = response.function_calls
    if not function_calls:
        print("Model answered directly (no tool called):", response.text)
        return

    tool_call = function_calls[0]
    args = dict(tool_call.args or {})
    print(f"[RAW TOOL CALL] name={tool_call.name}, args={args}")

    fn = TOOL_REGISTRY.get(tool_call.name)
    tool_result = fn(**args) if fn else {"error": f"Unknown tool {tool_call.name}"}
    print(f"[PYTHON TOOL RESULT] {tool_result}")

    contents.append(response.candidates[0].content)
    contents.append(
        types.Content(
            role="user",
            parts=[
                types.Part.from_function_response(
                    name=tool_call.name,
                    response=tool_result,
                )
            ],
        )
    )

    final_response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=contents,
        config=config,
    )
    print(f"[FINAL ANSWER] {final_response.text}")


if __name__ == "__main__":
    ask_agent("What's the status of order A123?")
    ask_agent("What's the status of order Z999?")
    ask_agent("What's the status of order E202?")

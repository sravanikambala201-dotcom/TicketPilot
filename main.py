
import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key from .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Check your .env file."
    )

client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.5-flash-lite"

# Fake order database for demonstration
ORDERS = {
    "A123": {
        "order_id": "A123",
        "status": "Shipped",
        "expected_delivery": "December 27, 2026"
    },
    "B456": {
        "order_id": "B456",
        "status": "Processing",
        "expected_delivery": "December 29, 2026"
    },
    "C789": {
        "order_id": "C789",
        "status": "Delivered",
        "expected_delivery": "December 23, 2026"
    },
    "D456": {
        "order_id": "D456",
        "status": "Out for delivery",
        "expected_delivery": "December 25, 2026"
    },
    "E789": {
        "order_id": "E789",
        "status": "Confirmed",
        "expected_delivery": "December 30, 2026"
    }
}


# Python tool function
def lookup_order_status(order_id: str) -> dict:
    """Look up an order using its order ID."""

    order = ORDERS.get(order_id.upper())

    if order:
        return order

    return {
        "order_id": order_id,
        "status": "not found",
        "message": "No order exists with this ID."
    }


# JSON function declaration
lookup_order_tool = types.FunctionDeclaration(
    name="lookup_order_status",
    description="Look up the current status of an order using its order ID.",
    parameters_json_schema={
        "type": "object",
        "properties": {
            "order_id": {
                "type": "string",
                "description": "The customer's order ID"
            }
        },
        "required": ["order_id"]
    }
)

tool = types.Tool(
    function_declarations=[lookup_order_tool]
)


def main():
    print("\n===== TicketPilot: Order Support Agent =====")

    order_id = input("Enter your order ID: ").strip()

    if not order_id:
        print("Please enter a valid order ID.")
        return

    user_prompt = (
        f"Please check the status of order {order_id}. "
        "Use the lookup_order_status tool to retrieve the information. "
        "Explain the result clearly to the customer. "
        "Do not invent order information."
    )

    user_content = types.Content(
        role="user",
        parts=[types.Part.from_text(text=user_prompt)]
    )

    # Step 1: Send prompt and tool schema to Gemini
    print("\n[1] Sending request to Gemini...")

    response = client.models.generate_content(
        model=MODEL,
        contents=[user_content],
        config=types.GenerateContentConfig(
            tools=[tool]
        )
    )

    # Step 2: Inspect the model's tool call
    if not response.function_calls:
        print("\nGemini did not request a tool call.")
        print(response.text)
        return

    function_call = response.function_calls[0]

    print("\n[2] Raw function call:")
    print("Function:", function_call.name)
    print("Arguments:")
    print(json.dumps(function_call.args, indent=4))

    if function_call.name != "lookup_order_status":
        print("Unexpected function requested.")
        return

    # Step 3: Execute the Python function
    print("\n[3] Executing Python function...")

    result = lookup_order_status(
        **function_call.args
    )

    print("Python function result:")
    print(json.dumps(result, indent=4))

    # Step 4: Send function result back to Gemini
    function_response_part = types.Part.from_function_response(
        name=function_call.name,
        response={"result": result}
    )
    function_response_content = types.Content(
    role="user",
    parts=[function_response_part]
    )

    print("\n[4] Sending tool result back to Gemini...")

    final_response = client.models.generate_content(
        model=MODEL,
        contents=[
            user_content,
            response.candidates[0].content,
            function_response_content
        ],
        config=types.GenerateContentConfig(
            tools=[tool]
        )
    )

    # Step 5: Display final answer
    print("\n===== FINAL CUSTOMER RESPONSE =====")
    print(final_response.text)


if __name__ == "__main__":
    main()

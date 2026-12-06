
import os
import json

from google import genai
from google.genai import types

from tools import calculate, get_current_datetime
from database import save_memory, get_memory, search_memory


MODEL = "gemini-3.5-flash-lite"


def get_client():
    """Create a Gemini API client."""

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key is missing. Check your .env file.")

    return genai.Client(api_key=api_key)


def decide_action(user_message):
    """Ask Gemini to understand the request and choose an action."""

    client = get_client()

    prompt = f"""
You are the decision-making system of an AI agent.

Understand the user's request and select exactly one action.

Available actions:

1. calculate
   Use for mathematical calculations.
   Provide the mathematical expression as argument.

2. get_datetime
   Use when the user asks for the current date or time.

3. save_memory
   Use when the user asks you to remember information.
   Provide a short memory_key and the information as argument.
   Use consistent keys such as favourite_language.

4. get_memory
   Use when the user asks about previously saved information.
   Use a relevant keyword in argument to search saved memories.
   For favourite programming language, use "language".

5. respond
   Use for normal questions that do not require a tool.
   Provide a direct response.

Return ONLY valid JSON in this format:

{{
    "action": "calculate",
    "argument": "100 * 50",
    "memory_key": "",
    "response": ""
}}

User request: {user_message}
"""

    result = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json"
        )
    )

    return json.loads(result.text)


def execute_action(plan):
    """Execute the action selected by the AI."""

    action = plan.get("action")
    argument = plan.get("argument", "")
    memory_key = plan.get("memory_key", "")

    if action == "calculate":
        return calculate(argument)

    elif action == "get_datetime":
        return get_current_datetime()

    elif action == "save_memory":
        if not memory_key or not argument:
            return "Please provide information to remember."

        return save_memory(memory_key, argument)

    elif action == "get_memory":
        keyword = argument or memory_key

        if not keyword:
            return "Please specify what information you want to retrieve."

        result = get_memory(memory_key) if memory_key else None

        if result is not None:
            return result

        matches = search_memory(keyword)

        if matches:
            return matches[0][1]

        return "No saved information was found."

    elif action == "respond":
        return plan.get("response", "How can I help you?")

    else:
        return "Sorry, I cannot perform that action."


def run_agent(user_message):
    """Main function that runs the AI agent."""

    try:
        # Step 1: Understand the request and decide an action
        plan = decide_action(user_message)

        # Step 2: Execute the selected tool
        tool_result = execute_action(plan)

        # Step 3: Generate the final response
        if plan.get("action") == "respond":
            return {
                "response": tool_result,
                "action": "respond",
                "tool_result": None
            }

        client = get_client()

        final_prompt = f"""
You are a helpful AI assistant.

User request: {user_message}

Action performed: {plan.get("action")}

Tool result: {tool_result}

Explain the result clearly and simply.
Do not claim that an action succeeded if its result indicates an error.
"""

        final_result = client.models.generate_content(
            model=MODEL,
            contents=final_prompt
        )

        return {
            "response": final_result.text,
            "action": plan.get("action"),
            "tool_result": str(tool_result)
        }

    except Exception as error:
        print("Agent error:", repr(error))

        return {
            "response": "Sorry, something went wrong. Please check the terminal for details.",
            "action": "error",
            "tool_result": None
        }

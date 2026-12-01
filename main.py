import argparse
import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from call_function import available_functions, call_function
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if api_key is None:
    raise RuntimeError("Invalid API Key")

client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
        )

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

def main():
    messages=[
        {
            "role": "system",
            "content": system_prompt,
        },

        {
            "role": "user",
            "content": args.user_prompt,
        }
    ]

    for _ in range(20):
        response = client.chat.completions.create(
                model="openrouter/free",
                messages=messages,
                tools=available_functions,
                temperature=0,
            )

        if response.usage is not None:
            message = response.choices[0].message
            messages.append(message)
            reply_text = message.content
            prompt_tokens = response.usage.prompt_tokens
            response_tokens = response.usage.completion_tokens

            if args.verbose:
                print(f"User prompt: {args.user_prompt}")
                print(f"Prompt tokens: {prompt_tokens}")
                print(f"Response tokens: {response_tokens}")

            if message.tool_calls:
                for tool_call in message.tool_calls:
                    # function_args = json.loads(tool_call.function.arguments or "{}")
                    # print(f"Calling function: {tool_call.function.name}({function_args})")
                    result_message = call_function(tool_call, verbose=args.verbose)

                    if not result_message["content"]:
                        raise RuntimeError("Function returned no content")

                    messages.append(result_message)

                    if args.verbose:
                        print(f"-> {result_message['content']}")


            else:
                print("Response:")
                print(reply_text)
                return

        else:
            raise RuntimeError("No usage")

    print("Error: Agent reached the 20-step limit without a final answer.")



if __name__ == "__main__":
    main()

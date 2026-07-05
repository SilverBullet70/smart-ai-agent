import json
import os
import argparse
from prompts import system_prompt
from dotenv import load_dotenv
from openai import OpenAI
from call_function import available_functions, call_function

load_dotenv()

def connect_client() :

    api_key = os.environ.get("OPENROUTER_API_KEY")
    if(api_key is None) :
        raise RuntimeError("API Key is None")

    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

def get_args() :

    parser = argparse.ArgumentParser(description="Chatbot, a smart agent")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    return parser.parse_args()


def main():
    print("Hello from smart-agent! How can I serve you today?\n")
    client = connect_client()

    args = get_args()

    model = "openrouter/free"
    messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": args.user_prompt},
        ]
    
    for _ in range(20):

        res = client.chat.completions.create(model=model, messages=messages, tools=available_functions, temperature=0)

        if args.verbose :
            print(f"User prompt: {args.user_prompt}")

            if res.usage is not None :

                p_tokens = res.usage.prompt_tokens
                r_tokens = res.usage.completion_tokens

                print(f"Prompt tokens: {p_tokens}\nResponse tokens: {r_tokens}\n")

            else :
                raise RuntimeError("failed request, usage is None")

        message = res.choices[0].message
        messages.append(message)

        if message.tool_calls is not None :
            for tool_call in message.tool_calls:
                result_message = call_function(tool_call, args.verbose)
                if result_message["content"] is None :
                    raise ValueError("Content is None")
                if args.verbose : 
                    print(f"-> {result_message['content']}")

                messages.append(result_message)
            print("finished excuted tool\n")
            continue

        print(message.content)
        return  exit(0)


    print("Exceeded number of iterations")
    return exit(1)

if __name__ == "__main__":
        main()

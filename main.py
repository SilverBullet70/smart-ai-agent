import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")
    

def main():
    print("Hello from smart-agent!")

    if(api_key is None) :
        raise RuntimeError("API Key is None")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )

    parser = argparse.ArgumentParser(description="Chatbot, a smart agent")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    model = "openrouter/free"
    messages=[
        {
            "role": "user",
            "content": args.user_prompt,
        }
    ]

    res = client.chat.completions.create(model=model, messages=messages,)

    if args.verbose :
        print(f"User prompt: {args.user_prompt}")

        if res.usage is not None :

            p_tokens = res.usage.prompt_tokens
            r_tokens = res.usage.completion_tokens

            print(f"Prompt tokens: {p_tokens}\nResponse tokens: {r_tokens}")

        else :
            raise RuntimeError("failed request, usage is None")

    print(res.choices[0].message.content)


if __name__ == "__main__":
    main()

import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
mdl = "gemini-2.0-flash-001"
prompt = sys.argv[1]
messages = [
    types.Content(role="user", parts=[types.Part(text=prompt)]),
]


def main():
    if len(prompt) < 2:
        print("command line prompt missing")
        sys.exit(1)
    answer = client.models.generate_content(model=mdl, contents=messages)
    print(answer.text)
    if "--verbose" in sys.argv:
        print(f"User prompt: {prompt}")
        print(f"Prompt tokens: {answer.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {answer.usage_metadata.candidates_token_count}")

if __name__ == "__main__":
    main()

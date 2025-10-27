import os
import sys
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
mdl = "gemini-2.0-flash-001"
prompt = sys.argv

def main():
    if len(prompt) < 2:
        print("command line prompt missing")
        sys.exit(1)
    answer = client.models.generate_content(model=mdl, contents=prompt[1])
    print(answer.text)
    print(f"Prompt tokens: {answer.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {answer.usage_metadata.candidates_token_count}")

if __name__ == "__main__":
    main()

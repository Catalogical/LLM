import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
mdl = "gemini-2.0-flash-001"
cntnt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."

def main():
    answer = client.models.generate_content(model=mdl, contents=cntnt)
    print(answer.text)
    print(f"Prompt tokens: {answer.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {answer.usage_metadata.candidates_token_count}")

if __name__ == "__main__":
    main()

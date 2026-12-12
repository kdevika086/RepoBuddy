import sys  #to read whats typed after filename
from dotenv import load_dotenv
from google import genai
from google.genai import types   #bring googles settings class

load_dotenv()
client = genai.Client()
MODEL = "gemini-3.5-flash-lite"
SYSTEM_RULES = (
    "You answer questions about code. "
    "Use ONLY the file provided. "
    "If the answer is not in the file, say 'This is not in the file'. "
    "Do not guess or invent anything. "
    "When you mention code, say which line or function it is in. "
)

def ask_about_file(path,question):
    with open(path, "r", encoding="utf-8") as f:
        code= f.read()

    prompt = f"Here is a file:\n\n{code}\n\nQuestion: {question}"

    response = client.models.generate_content(
        model=MODEL, 
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_RULES,
            temperature=0,  #randomness (model picks most likely words everytime)
        ),
    )
    print(response.text)

    print("\n--- tokens in:", response.usage_metadata.prompt_token_count,
        "| tokens out:", response.usage_metadata.candidates_token_count)

ask_about_file(sys.argv[1], sys.argv[2])
from dotenv import load_dotenv
from google import genai

load_dotenv()

#connecting to google
client = genai.Client()   #create client
MODEL = "gemini-3.5-flash"
response = client.models.generate_content(
    model=MODEL,
    contents="Explain what is a GitHub repository briefly"
)

print(response.text)





import os
from openai import OpenAI
from dotenv import load_dotenv


load_dotenv(override=True)

api_key = os.getenv("OPENAI_API_KEY")
print(f"API Key from os.getenv: {api_key[:15]}...")

# Check if .env file exists in current directory
if os.path.exists(".env"):
    with open(".env", "r") as f:
        print("First line of .env:", f.readline().strip())
        for line in f:
            if "OPENAI_API_KEY" in line:
                print("Found in .env:", line.strip()[:25] + "...")


client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)

try:
    response = client.chat.completions.create(
        model="mistralai/mistral-7b-instruct",
        messages=[
            {"role": "user", "content": "Say hello!"}
        ]
    )
    print("Success!")
    print(f"Response: {response.choices[0].message.content}")
except Exception as e:
    print(f"Error: {e}")

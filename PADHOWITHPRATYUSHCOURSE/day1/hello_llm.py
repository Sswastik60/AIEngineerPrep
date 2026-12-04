import os
from dotenv import load_dotenv
from groq import Groq
load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ_API_KEY is not set in the environment variables.")

client = Groq(api_key=my_api_key)
model ="openai/gpt-oss-120b"
role = "user"
content = "do you know ishow speed?"
message = {"role": role, "content": content}
messages = [message]
response = client.chat.completions.create(model=model, messages=messages)
print(response)
print("||||||||||||||||||||||||||||||||||||||||")
print(response.choices[0].message.content)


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
content = "Suggest me a name for my clothing company one word name"

#SYSTEM PROMPT
message_system = {"role": "system", "content": "You are my brand manager suggests name for my clothing company.suggest exactly one word"}
message = {"role": role, "content": content}
messages = [message_system, message]

response = client.chat.completions.create(model=model, messages=messages,temperature=2)
# print(response)
print("||||||||||||||||||||||||||||||||||||||||")
print(response.choices[0].message.content)


import os
from dotenv import load_dotenv
from groq import Groq
load_dotenv()

#USING PYDANTIC
from pydantic import BaseModel
class Ticket(BaseModel):
    name:str
    email:str
    issue:str

schema=Ticket.model_json_schema()

response_format={
    "type":"json_object"
}

system_prompt=f"""
Extract the personal information from the ticket strictly based on this schema and give me a json output.{schema}
"""

message_system={
    "role":"system",
    "content": system_prompt
}


my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ_API_KEY is not set in the environment variables.")

client = Groq(api_key=my_api_key)
model ="openai/gpt-oss-120b"
role = "user"
text="Hello my name is Swastik I have an iphone which is not working at all my address is delhi My email is abc@gmail.com contact number 123456789"
prompt=f"""
This is a customer ticket please extract the personal information from this.{text}
"""

message = {"role": role, "content": prompt}
messages = [message_system,message]
response = client.chat.completions.create(model=model, messages=messages, response_format=response_format)

print("--------------------------------")
# print(response.choices[0].message.content)


#HOW TO READ THIS DATA
answer=response.choices[0].message.content
import json
raw_json=answer
data_file=json.loads(raw_json)
ticket=Ticket(**data_file)
print(ticket.name)
print(ticket.email)
print(ticket.issue)

# 1. Take inputs: Upload a resume in PDF or Word format and get a list of required skills, experience, and projects from HR.
# 2. Extract and compare: Read the resume’s text and check which HR requirements are present.
# 3. Show the result: Calculate the percentage of requirements matched and display which ones were found or missing.

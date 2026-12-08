import os
from dotenv import load_dotenv
from groq import Groq
load_dotenv()

my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ_API_KEY is not set in the environment variables.")

client = Groq(api_key=my_api_key)
model ="openai/gpt-oss-120b"
prompt1="Hello, I am a language model. How can I assist you today?"
prompt2="Explain time travel in detail."
prompt3="write a 1000 word essay on the impact of climate change on global agriculture."
role = "user"
prompts=[prompt1, prompt2, prompt3]
for prompt in prompts:
    message = {"role": role, "content": prompt}
    messages = [message]
    response = client.chat.completions.create(model=model, messages=messages,max_tokens=1000)
    usage = response.usage
    print(f"Prompt: {prompt}-->your token usage is: {usage.prompt_tokens} prompt tokens, {usage.completion_tokens} completion tokens, {usage.total_tokens} total tokens ,finishh_reason: {response.choices[0].finish_reason}")
    print("----------------------------------------------------------------------")
    # Token usage is calculated based on the number of tokens in the prompt and the number of tokens in the completion. The total token usage is the sum of prompt tokens and completion tokens. The finish_reason indicates why the model stopped generating text, which can be "stop", "length", or other reasons.


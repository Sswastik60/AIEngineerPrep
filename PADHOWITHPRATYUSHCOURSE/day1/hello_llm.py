import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
load_dotenv()

# Day 1: Python Project Setup
# 1. Created a project using uv init day1 and entered it using cd day1.
# 2. Created a virtual environment with Python 3.14.5 using uv venv --python 3.14.5. Python 3.11 was incompatible with the project’s requirement of Python 3.14 or newer.
# 3. Activated the environment using .venv\Scripts\activate and checked the version using python --version. The (day1) prefix showed that the environment was active.
# 4. Opened hello_llm.py in VS Code using code hello_llm.py.
# 5. Installed the required packages using uv add groq python-dotenv. Groq is used to interact with the Groq API, and python-dotenv loads environment variables from a .env file.
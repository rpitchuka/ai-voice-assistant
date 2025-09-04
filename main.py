import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from stt_service import audio_prompt

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

openai_model = ChatOpenAI(api_key= api_key, model_name = "gpt-4o-mini")

audio_message = audio_prompt()

response = openai_model.invoke(audio_message)
print(response.content)
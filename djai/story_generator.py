import os
from openai import OpenAI
from dotenv import load_dotenv
from . import portfolio_data
from django.http import JsonResponse
from decouple import Config

env_path = r'D:\djangoai\.env'

token = Config("GITHUB_TOKEN")
if not token:
    raise ValueError("GITHUB_TOKEN environment variable not set")

endpoint = "https://models.github.ai/inference"
model = "openai/gpt-4.1"

client = OpenAI(base_url=endpoint, api_key=token)


def generate_answer(words):
    response = get_ai_response(words)
    return response


def get_ai_response(user_question):
    context = portfolio_data.portfolio
    system_prompt = f"""
    You are an assistant trained on Asfand's portfolio. 
    Answer questions based on the info provided in : {context}
    Question : {user_question}
"""
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": system_prompt}], temperature=0.8, max_tokens=1000
    )
    response = response.choices[0].message.content.strip()
    return response

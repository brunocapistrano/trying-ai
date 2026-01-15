from dotenv import load_dotenv

from openai import OpenAI

import os


load_dotenv()  

secret_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(
    api_key=secret_key
)

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {'role': 'system', 'content': 'You are a helpful assistant.'},
        {'role': 'user', 'content': 'Hello! How are you?'}
    ]
    # stream=True
)

print(response.choices[0].message.content)

# for chunk in response:
#     if chunk.choices[0].delta.content is not None:
#         print(chunk.choices[0].delta.content, end='', flush=True)
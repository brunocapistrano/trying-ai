from dotenv import load_dotenv

from openai import OpenAI

import os


load_dotenv()  

secret_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(
    api_key=secret_key
)

response = client.images.generate(
    model="dall-e-3",
    prompt="A beautiful sunset over a mountain range",
    size="1024x1024",
    quality="standard",
    n=1
)

image_url = response.data[0].url
print(image_url)
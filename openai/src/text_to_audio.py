from dotenv import load_dotenv

from openai import OpenAI

import os


load_dotenv()  

secret_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(
    api_key=secret_key
)

response = client.audio.speech.create(
    model="tts-1",
    voice="shimmer",
    input='Hello, Bruno!'
)

response.write_to_file('output_audio.mp3')
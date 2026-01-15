from dotenv import load_dotenv

from openai import OpenAI

import os


load_dotenv()  

secret_key = os.getenv("OPENAI_API_KEY")

client = OpenAI(
    api_key=secret_key
)

audio_file = open("./output_audio.mp3", "rb")

transcription = client.audio.transcriptions.create(
    model="whisper-1",
    file=audio_file
)

print(transcription.text)
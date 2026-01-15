from dotenv import load_dotenv
import os

from langchain_google_genai import ChatGoogleGenerativeAI


load_dotenv()
os.environ['GOOGLE_API_KEY'] = os.getenv("GOOGLE_API_KEY")

model = ChatGoogleGenerativeAI(
    model='gemini-3-flash-preview',
    temperature=2.0,
)

messages = [
    (
        "system",
        "You are a helpful assistant that translates English to French. Translate the user sentence.",
    ),
    (
        "human", 
        "I love programming."
    ),
]

reponse = model.invoke(messages)

print(reponse.text)
from dotenv import load_dotenv
import os

from langchain_openai import OpenAI, ChatOpenAI


load_dotenv()
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY")

# model = OpenAI()

# reponse = model.invoke(
#     input="What is the capital of France?",
#     temperature=0.1,
#     max_tokens=50
# )

# print(reponse)

model_chat = ChatOpenAI(
    model="gpt-3.5-turbo",
)

mensagem = [
    {'role': 'system', 'content': 'You are a helpful assistant.'},
    {'role': 'user', 'content': 'Hello! How are you?'}
]

response2 = model_chat.invoke(
    mensagem
)

print(response2.content)
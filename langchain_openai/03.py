from dotenv import load_dotenv
import os

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate


load_dotenv()
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY")

model_chat = ChatOpenAI(
    model="gpt-3.5-turbo",
)

template = '''
Traduza o texto do {idioma_origem} para o {idioma_destino}:
{texto}
'''

prompt_template = PromptTemplate(
    template=template,
)

prompt = prompt_template.format(
    idioma_origem="inglês",
    idioma_destino="russo",
    texto="Hello, how are you?",
)

print(f'Prompt gerado:\n{prompt}\n')

response = model_chat.invoke(
    prompt
)

print(f'Resposta do modelo:\n{response.content}')
from dotenv import load_dotenv
import os

from langchain_openai import OpenAI
from langchain_community.cache import InMemoryCache, SQLiteCache
from langchain_core.globals import set_llm_cache


load_dotenv()
os.environ['OPENAI_API_KEY'] = os.getenv("OPENAI_API_KEY")

model = OpenAI()

# set_llm_cache(InMemoryCache())
set_llm_cache(SQLiteCache(database_path="llm_cache.db"))

prompt = "Has Mount Everest ever been underwater?"

response1 = model.invoke(
    input=prompt
)
response2 = model.invoke(
    input=prompt
)

print(f'Chamada 1: {response1}')
print(f'Chamada 2: {response2}')
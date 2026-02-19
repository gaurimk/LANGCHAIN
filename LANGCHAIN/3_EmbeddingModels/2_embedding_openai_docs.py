from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
load_dotenv()

llm = OpenAIEmbeddings(model='text-embedding-3-large', dimensions=32)

documents = [
    'what is the most used app in the history of editing',
    'who is the main hero for the independence of india',
    'what you can tell me about the northern lights'
]

result = llm.embed_documents(documents)

print(result)
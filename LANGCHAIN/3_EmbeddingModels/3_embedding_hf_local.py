from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')
documents = [
    'who is considered the father of the poetry',
    'what are the api keys used in todays present world of AI',
    'who is selena gomez'
]

vector = llm.embed_documents(documents)

print(str(vector))
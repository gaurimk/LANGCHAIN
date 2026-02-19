from langchain_community.tools import DuckDuckGoSearchRun
from dotenv import load_dotenv

load_dotenv()

search_tool = DuckDuckGoSearchRun()

results = search_tool.invoke("Top news in maharashtra")

print(results)
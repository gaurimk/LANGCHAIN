from langchain_community.tools import ShellTool
from dotenv import load_dotenv

load_dotenv()

shell_tool = ShellTool()

results = shell_tool.invoke('ls')

print(results)
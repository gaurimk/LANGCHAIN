from langchain_openai import OpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()
model = OpenAI()

template2 = PromptTemplate(
    template = "Greet the person in 5 languages. The name of the person is {name}",
    input_variables = ['name']
)
prompt = template2.invoke({'name':'gauri'})
result = model.invoke(prompt)

print(result)
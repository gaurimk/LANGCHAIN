from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()

llm = ChatOpenAI()

#1st prompt -> detailed report
template1 = PromptTemplate(
    template = "write a detialed report on {topic}",
    input_variables=['topic']
)

#2nd prompt -> summary
template2 = PromptTemplate(
    template = "Write a 5 line summary on the following text./n{text}",
    input_variables=['text']
)

prompt1 = template1.invoke({"topic":'northern lights'})

result = llm.invoke(prompt1)

prompt2 = template2.invoke({"text":result.content})

result1 = llm.invoke(prompt2)

print(result.content)

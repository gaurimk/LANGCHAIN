from langchain_community.document_loaders import WebBaseLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI()
parser = StrOutputParser()

prompt = PromptTemplate(
    template = "Answer the following question \n {question} from the follwoing text - \n {text}",
    input_variables=['question','text']
)

url = 'https://www.amazon.in/gp/aw/d/B0DSHWNR64/?_encoding=UTF8&pd_rd_plhdr=t&aaxitk=5b97da0c06c35f26133cf1b5375e230a&hsa_cr_id=0&qid=1771433881&sr=1-1-e0fa1fdd-d857-4087-adda-5bd576b25987&aref=ezlfC8b37c&ref_=sbx_s_sparkle_sbtcd_asin_0_bkgd&pd_rd_w=7FWTe&content-id=amzn1.sym.6dfd6df7-44a2-4792-8c83-3ac8a4ba533a%3Aamzn1.sym.6dfd6df7-44a2-4792-8c83-3ac8a4ba533a&pf_rd_p=6dfd6df7-44a2-4792-8c83-3ac8a4ba533a&pf_rd_r=N2PACPNDY27RZFKB6PF5&pd_rd_wg=rAmcw&pd_rd_r=0c2ae542-0893-4185-aa15-71d449c15cee&th=1'
loader = WebBaseLoader(url)

docs = loader.load()

chain = prompt | model | parser
print(chain.invoke({'question':'What is the prodcut that we are talking about?', 'text':docs[0].page_content}))
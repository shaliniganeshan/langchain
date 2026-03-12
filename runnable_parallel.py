from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableParallel
from langchain_core.output_parsers import StrOutputParser,JsonOutputParser
from langchain_core.prompts import PromptTemplate

from dotenv import load_dotenv
load_dotenv()

model = ChatOpenAI()

parser = StrOutputParser()

prompt_template1 = PromptTemplate.from_template(
    "Define {topic}"
)
prompt_template2 = PromptTemplate.from_template(
    "Give an example of {topic}"
)

define_chain1 = prompt_template1 | model | parser
example_chain2 = prompt_template2 | model | parser

merge_chain = RunnableParallel({
    "define":define_chain1,
    "example":example_chain2
})

result = merge_chain.invoke({"topic":"Machine Learning"})
print(result)
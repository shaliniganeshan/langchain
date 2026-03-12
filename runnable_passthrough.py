from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough,RunnableSequence,RunnableParallel

from dotenv import load_dotenv
load_dotenv()

model = ChatOpenAI(model = "gpt-4o-mini",temperature=0)
parser = StrOutputParser()
prompt_template = PromptTemplate.from_template(
    "explain the {topic}"
)
chain_1 = prompt_template | model | parser

merge_chain = RunnableParallel({
    "topic": RunnablePassthrough(),
    "explanation":chain_1
})

print(merge_chain.invoke({"topic": "Deep Learning"}))
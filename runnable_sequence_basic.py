from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableSequence
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

from dotenv import load_dotenv
load_dotenv()

model = ChatOpenAI(model = "gpt-4o-mini")

parser = StrOutputParser()

prompt_template = PromptTemplate.from_template(
    "Explain {topic} in one sentence",
    )
chain = RunnableSequence(prompt_template,model,parser)

print(chain.invoke({"topic":"Neural Networks"}))